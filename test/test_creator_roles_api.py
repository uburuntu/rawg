import rawg
from test.api_case import ApiTestCase


class TestCreatorRolesApi(ApiTestCase):
    api_class = rawg.CreatorRolesApi

    async def test_creator_roles_list(self):
        await self.api.creator_roles_list(page=2, _preload_content=False)
        self.assert_get('/creator-roles', page='2')
