from mdpo.md import parse_link_references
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


def test_disable_link_definitions(tmp_file):
    content = '''See [one], [two] and [three].

[one]: first
<!-- mdpo-disable -->

[two]: second "Two"

<!-- mdpo-enable -->
[three]: third
'''
    catalog = markdown_to_pofile(content)
    assert [entry.msgid for entry in catalog] == [
        'See [one], [two] and [three].',
        '[one]: first',
        '[three]: third',
    ]
    # Ignore a prior translation for the disabled definition, but keep the
    # definition itself so that its shortcut still works.
    old_catalog = '''msgid "[two]: second \\"Two\\""
msgstr "[two]: changed"

msgid "[three]: third"
msgstr "[three]: translated"
'''
    with tmp_file(old_catalog, '.po') as path:
        output = pofile_to_markdown(content, path)
    assert output == '''See [one], [two] and [three].

[one]: first
[two]: second "Two"
[three]: translated
'''


def test_disable_image_definition_with_alias():
    content = '''![Image][photo]

<!-- off -->
[photo]: image.jpg
'''
    kwargs = {'command_aliases': {'off': 'disable'}}
    assert [entry.msgid for entry in markdown_to_pofile(content, **kwargs)] == [
        '![Image][photo]',
    ]
    assert '[photo]: image.jpg' in pofile_to_markdown(content, [], **kwargs)


def test_disable_example_in_code_block():
    content = '''See [example].

```md
<!-- mdpo-disable -->
```

[example]: example.com
'''
    assert markdown_to_pofile(content).find('[example]: example.com')


def test_parse_link_references_includes_disabled_but_not_fenced():
    content = '''<!-- mdpo-disable -->
[one]: example.com "Title"

~~~md
[example]: fake
~~~
'''
    assert parse_link_references(content) == [('one', 'example.com', 'Title')]


def test_only_identical_definitions_are_deduplicated():
    content = '''See [one] and [two].

[one]: dest
[one]: dest
[two]: dest
'''
    assert pofile_to_markdown(content, []) == '''See [one] and [two].

[one]: dest
[two]: dest
'''
