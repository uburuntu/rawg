"""Opt-in smoke test for the installed RAWG distribution. No game data is logged."""

import argparse
import asyncio
import json
import logging
import os
import sys

import rawg


class ContractError(Exception):
    """A safe description of a response mismatch, without server data."""


def require(condition, message):
    if not condition:
        raise ContractError(message)


def check_result(client, value, key):
    response = client.last_response
    require(response.status == 200, 'unexpected success status')
    require(key not in response.data and key not in repr(value), 'credential in page or response')
    body = json.loads(response.data)
    if 'results' in body:
        records = body['results']
        models = getattr(value, 'results', None)
        require(isinstance(models, list), 'page was decoded as a single object')
        require(len(models) == len(records), 'wrong number of decoded rows')
        require(value.count == body['count'], 'page count mismatch')
    else:
        records, models = [body], [value]
    for record, model in zip(records, models):
        require('id' in record and record['id'] == model.id, 'record ID mismatch')
        for field in ('name', 'slug'):
            if field in record and field in model.attribute_map:
                require(record[field] == getattr(model, field), 'field mismatch')
        extra = set(record) - set(model.attribute_map.values())
        require(extra.issubset(getattr(model, 'additional_properties', {})),
                'undocumented fields lost')


async def run(key, all_routes):
    async with rawg.AsyncClient(key, timeout=20) as client:
        require(client.configuration.host == 'https://api.rawg.io/api', 'unexpected API host')
        passed = []
        restricted = []

        async def call(method, **kwargs):
            await asyncio.sleep(0.4)
            value = await method(**kwargs)
            check_result(client, value, key)
            passed.append(method.__name__)
            print('OK', method.__name__)
            return value

        games = client.games
        hits = await call(client.search, title='Portal 2', page_size=2)
        require(hits.results and hits.results[0].slug == 'portal-2', 'expected game not found')
        target = hits.results[0]
        by_id = await call(client.game, id_or_slug=target.id)
        by_slug = await call(games.games_read, id=target.slug)
        require(by_id.id == by_slug.id == target.id, 'ID and slug resolve to different games')

        require(isinstance(target.genres[0], rawg.Genre) and isinstance(target.tags[0], rawg.Tag),
                'search metadata missing')
        require(by_id.description_raw and isinstance(by_id.developers[0], rawg.Developer)
                and isinstance(by_id.stores[0].store, rawg.Store), 'game details missing')

        for read, slug in [
            (games.games_achievements_read, target.slug),
            (games.games_movies_read, 'grand-theft-auto-v'),
            (games.games_reddit_read, target.slug),
        ]:
            page = await call(read, id=slug, page=2, page_size=2)
            require(len(page.results) == 2 and page.previous, 'page two unavailable')

        developers = client.developers
        matches = await call(developers.developers_list, search='Electronic Arts', page_size=1)
        require(matches.results and matches.results[0].name == 'Electronic Arts',
                'developer search mismatch')
        if not all_routes:
            return passed, restricted

        for listing in (games.games_additions_list, games.games_development_team_list,
                        games.games_game_series_list, games.games_parent_games_list,
                        games.games_screenshots_list, games.games_stores_list):
            await call(listing, game_pk=target.id, page_size=2)
        await call(rawg.CreatorRolesApi(client).creator_roles_list, page_size=2)
        await call(rawg.PlatformsApi(client).platforms_lists_parents_list, page_size=2)
        for name, api in [
            ('creators', rawg.CreatorsApi(client)),
            ('developers', developers),
            ('genres', rawg.GenresApi(client)),
            ('platforms', rawg.PlatformsApi(client)),
            ('publishers', rawg.PublishersApi(client)),
            ('stores', rawg.StoresApi(client)),
            ('tags', rawg.TagsApi(client)),
        ]:
            page = await call(getattr(api, name + '_list'), page_size=2)
            require(page.results, 'no items available for detail lookup')
            await call(getattr(api, name + '_read'), id=page.results[0].id)

        # Report access restrictions separately, after checking authenticated reads.
        for read in (games.games_suggested_read, games.games_twitch_read, games.games_youtube_read):
            try:
                await call(read, id=target.id)
            except rawg.ApiException as exc:
                if exc.status not in (401, 403):
                    raise
                restricted.append('{} (HTTP {})'.format(read.__name__, exc.status))
                print('RESTRICTED', read.__name__, 'HTTP', exc.status)
        return passed, restricted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--all', action='store_true', help='try all 30 reads (32 requests)')
    args = parser.parse_args()
    key = os.environ.get('RAWG_API_KEY', '').strip()
    if not key:
        sys.exit('Set RAWG_API_KEY before running the live checks.')
    logging.disable(logging.CRITICAL)
    try:
        passed, restricted = asyncio.run(run(key, args.all))
        summary = '{} requests passed, {} restricted.'.format(len(passed), len(restricted))
        if restricted:
            summary += '\n\n' + '\n'.join('- ' + entry for entry in restricted)
        print(summary)
        if os.environ.get('GITHUB_STEP_SUMMARY'):
            with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as out:
                print('### RAWG live checks\n\n' + summary, file=out)
    except ContractError as exc:
        sys.exit('Response check failed. ' + str(exc))
    except rawg.ApiException as exc:
        # HTTP exceptions may include the request URL and credentials.
        code = exc.status if isinstance(exc.status, int) else 'unknown'
        sys.exit('RAWG request failed with status {}'.format(code))
    except Exception as exc:
        sys.exit('Live check failed with {}'.format(type(exc).__name__))


if __name__ == '__main__':
    main()
