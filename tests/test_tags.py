# coding: utf-8

from flask import url_for

from conduit.articles.models import Tags


class TestTags:

    def test_get_tags_sorted_alphabetically(self, testapp):
        for tagname in ('zeta', 'Alpha', 'beta'):
            Tags(tagname).save()

        resp = testapp.get(url_for('articles.get_tags'))
        assert resp.json == {'tags': ['Alpha', 'beta', 'zeta']}
