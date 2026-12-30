from mdpo.md2po import markdown_to_pofile
from mdpo.po2md import pofile_to_markdown


def test_shortcuts_sharing_destination(tmp_file):
    content = '''Text with [link1] and [link2].

[LINK1]: example.com
[link2]: example.com
'''
    catalog = markdown_to_pofile(content)
    assert catalog[0].msgid == 'Text with [link1] and [link2].'
    assert pofile_to_markdown(content, []) == content

    catalog[0].msgstr = 'Texto con [uno] y [dos].'
    catalog[1].msgstr = '[uno]: example.es'
    catalog[2].msgstr = '[dos]: example.org'
    with tmp_file(str(catalog), '.po') as path:
        assert pofile_to_markdown(content, path) == '''Texto con [uno] y [dos].

[uno]: example.es
[dos]: example.org
'''


def test_shortcuts_consider_link_titles():
    content = '''[First][a] and [b].

[a]: example.com "First"
[B]: example.com "Second"
'''
    assert markdown_to_pofile(content)[0].msgid == '[First][a] and [b].'
    assert pofile_to_markdown(content, []) == content
