import os

import polib

from mdpo.md2po import markdown_to_pofile


def test_location_paragraphs(tmp_file):
    markdown_content = '''Foo 1

# Foo 2

- Foo 3
   - Foo 4

1. Foo 5
   1. Foo 6

> Foo 7
>
> - Foo 8
>
> 1. Foo 9
'''

    with tmp_file(markdown_content, '.md') as md_filepath:
        expected_output = f'''#
msgid ""
msgstr ""

#: {md_filepath}:b1-paragraph
msgid "Foo 1"
msgstr ""

#: {md_filepath}:b2-header
msgid "Foo 2"
msgstr ""

#: {md_filepath}:b3-ul
msgid "Foo 3"
msgstr ""

#: {md_filepath}:b3-ul
msgid "Foo 4"
msgstr ""

#: {md_filepath}:b4-ol
msgid "Foo 5"
msgstr ""

#: {md_filepath}:b4-ol
msgid "Foo 6"
msgstr ""

#: {md_filepath}:b5-quote
msgid "Foo 7"
msgstr ""

#: {md_filepath}:b5-quote
msgid "Foo 8"
msgstr ""

#: {md_filepath}:b5-quote
msgid "Foo 9"
msgstr ""
'''

        output = markdown_to_pofile(md_filepath)
    assert str(output) == expected_output


def test_location_headers(tmp_file):
    markdown_content = '''# Foo 1

- # Foo 2
   - # Foo 3

1. # Foo 4
   1. Foo 5

> # Foo 6
>
> - # Foo 7
>
> 1. # Foo 8
'''

    with tmp_file(markdown_content, '.md') as md_filepath:
        expected_output = f'''#
msgid ""
msgstr ""

#: {md_filepath}:b1-header
msgid "Foo 1"
msgstr ""

#: {md_filepath}:b2-ul
msgid "Foo 2"
msgstr ""

#: {md_filepath}:b2-ul
msgid "Foo 3"
msgstr ""

#: {md_filepath}:b3-ol
msgid "Foo 4"
msgstr ""

#: {md_filepath}:b3-ol
msgid "Foo 5"
msgstr ""

#: {md_filepath}:b4-quote
msgid "Foo 6"
msgstr ""

#: {md_filepath}:b4-quote
msgid "Foo 7"
msgstr ""

#: {md_filepath}:b4-quote
msgid "Foo 8"
msgstr ""
'''

        output = markdown_to_pofile(md_filepath)
    assert str(output) == expected_output


def test_location_quotes(tmp_file):
    markdown_content = '''> Foo 1

- Foo 2
- Foo 3
   > Foo 4

1. # Foo 5

> > Foo 6
>
> > Foo 7
'''

    with tmp_file(markdown_content, '.md') as md_filepath:
        expected_output = f'''#
msgid ""
msgstr ""

#: {md_filepath}:b1-quote
msgid "Foo 1"
msgstr ""

#: {md_filepath}:b2-ul
msgid "Foo 2"
msgstr ""

#: {md_filepath}:b2-ul
msgid "Foo 3"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Foo 4"
msgstr ""

#: {md_filepath}:b4-ol
msgid "Foo 5"
msgstr ""

#: {md_filepath}:b5-quote
msgid "Foo 6"
msgstr ""

#: {md_filepath}:b5-quote
msgid "Foo 7"
msgstr ""
'''

        output = markdown_to_pofile(md_filepath)

    assert str(output) == expected_output


def test_location_unordered_lists(tmp_file):
    markdown_content = '''- Foo 1
- Foo 2
   - Foo 3
      - Foo 4
   - Foo 5
- Foo 6

1. Foo 7
1. Foo 8
   - Foo 9
   - Foo 10

> Foo 11
>
> - Foo 12
>    - Foo 13
'''

    with tmp_file(markdown_content, '.md') as md_filepath:
        expected_output = f'''#
msgid ""
msgstr ""

#: {md_filepath}:b1-ul
msgid "Foo 1"
msgstr ""

#: {md_filepath}:b1-ul
msgid "Foo 2"
msgstr ""

#: {md_filepath}:b1-ul
msgid "Foo 3"
msgstr ""

#: {md_filepath}:b1-ul
msgid "Foo 4"
msgstr ""

#: {md_filepath}:b1-ul
msgid "Foo 5"
msgstr ""

#: {md_filepath}:b1-ul
msgid "Foo 6"
msgstr ""

#: {md_filepath}:b2-ol
msgid "Foo 7"
msgstr ""

#: {md_filepath}:b2-ol
msgid "Foo 8"
msgstr ""

#: {md_filepath}:b2-ol
msgid "Foo 9"
msgstr ""

#: {md_filepath}:b2-ol
msgid "Foo 10"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Foo 11"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Foo 12"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Foo 13"
msgstr ""
'''
        output = markdown_to_pofile(md_filepath)

    assert str(output) == expected_output


def test_location_ordered_lists(tmp_file):
    markdown_content = '''1. Foo 1
1. Foo 2
   1. Foo 3
      1. Foo 4
   1. Foo 5
1. Foo 6

- Foo 7
- Foo 8
   1. Foo 9
   1. Foo 10

> Foo 11
>
> 1. Foo 12
>    1. Foo 13
'''

    with tmp_file(markdown_content, '.md') as md_filepath:
        expected_output = f'''#
msgid ""
msgstr ""

#: {md_filepath}:b1-ol
msgid "Foo 1"
msgstr ""

#: {md_filepath}:b1-ol
msgid "Foo 2"
msgstr ""

#: {md_filepath}:b1-ol
msgid "Foo 3"
msgstr ""

#: {md_filepath}:b1-ol
msgid "Foo 4"
msgstr ""

#: {md_filepath}:b1-ol
msgid "Foo 5"
msgstr ""

#: {md_filepath}:b1-ol
msgid "Foo 6"
msgstr ""

#: {md_filepath}:b2-ul
msgid "Foo 7"
msgstr ""

#: {md_filepath}:b2-ul
msgid "Foo 8"
msgstr ""

#: {md_filepath}:b2-ul
msgid "Foo 9"
msgstr ""

#: {md_filepath}:b2-ul
msgid "Foo 10"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Foo 11"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Foo 12"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Foo 13"
msgstr ""
'''

        output = markdown_to_pofile(md_filepath)
    assert str(output) == expected_output


def test_location_code_blocks(tmp_file):
    markdown_content = '''<!-- mdpo-include-codeblock -->
```python
foo = "bar"
```

```javascript
var foo = "bar";
```

<!-- mdpo-include-codeblock -->

    int foo;

- Foo
   - Bar

      <!-- mdpo-include-codeblock -->
      ```python
      code_which_must_be_included = True
      ```

> <!-- mdpo-include-codeblock -->
> ```javascript
> var codeWhichMustBeIncluded = true;
> ```
'''

    with tmp_file(markdown_content, '.md') as md_filepath:
        expected_output = f'''#
msgid ""
msgstr ""

#: {md_filepath}:b2-code
msgid "foo = \\"bar\\"\\n"
msgstr ""

#: {md_filepath}:b5-code
msgid "int foo;\\n"
msgstr ""

#: {md_filepath}:b6-ul
msgid "Foo"
msgstr ""

#: {md_filepath}:b6-ul
msgid "Bar"
msgstr ""

#: {md_filepath}:b6-ul
msgid "code_which_must_be_included = True\\n"
msgstr ""

#: {md_filepath}:b7-quote
msgid "var codeWhichMustBeIncluded = true;\\n"
msgstr ""
'''

        output = markdown_to_pofile(md_filepath)
    assert str(output) == expected_output


def test_location_html(tmp_file):
    markdown_content = '''<!-- a comment -->

<!-- another comment -->

paragraph
'''

    with tmp_file(markdown_content, '.md') as md_filepath:
        expected_output = f'''#
msgid ""
msgstr ""

#: {md_filepath}:b3-paragraph
msgid "paragraph"
msgstr ""
'''

        output = markdown_to_pofile(md_filepath)
    assert str(output) == expected_output


def test_location_tables(tmp_file):
    markdown_content = '''paragraph

| Foo 1      | Foo 2  | Foo 3  | Foo 4  |
| ---------- | :----- | -----: | :----: |
| Foo 5      | Foo 6  | Foo 7  | Foo 8  |
| Foo 9      | Foo 10 | Foo 11 | Foo 12 |

> | Bar 1      | Bar 2  | Bar 3  | Bar 4  |
> | ---------- | :----- | -----: | :----: |
> | Bar 5      | Bar 6  | Bar 7  | Bar 8  |
> | Bar 9      | Bar 10 | Bar 11 | Bar 12 |
'''

    with tmp_file(markdown_content, '.md') as md_filepath:
        expected_output = f'''#
msgid ""
msgstr ""

#: {md_filepath}:b1-paragraph
msgid "paragraph"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 1"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 2"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 3"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 4"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 5"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 6"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 7"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 8"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 9"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 10"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 11"
msgstr ""

#: {md_filepath}:b2-table
msgid "Foo 12"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 1"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 2"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 3"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 4"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 5"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 6"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 7"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 8"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 9"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 10"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 11"
msgstr ""

#: {md_filepath}:b3-quote
msgid "Bar 12"
msgstr ""
'''

        output = markdown_to_pofile(md_filepath)

    assert str(output) == expected_output


def test_location_file_independent(tmp_dir):
    """Location block counters should be reset for each file."""
    with tmp_dir([
        ('foo.md', '# Foo\n'),
        ('bar.md', '# Bar\n'),
    ]) as (filesdir, foo_md_filepath, bar_md_filepath):
        expected_output = f'''#
msgid ""
msgstr ""

#: {bar_md_filepath}:b1-header
msgid "Bar"
msgstr ""

#: {foo_md_filepath}:b1-header
msgid "Foo"
msgstr ""
'''

        output = markdown_to_pofile(os.path.join(filesdir, '*.md'))

    assert str(output) == expected_output


def test_location_round_trip(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / 'file.md').write_text('# Heading\n\n- Item\n', encoding='utf-8')
    output = markdown_to_pofile('file.md')
    reloaded = polib.pofile(str(output))

    assert len(reloaded.find('Item').occurrences) == 1
    assert '#: file.md:b2-ul' in str(reloaded)


def test_location_refresh_existing_translation(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / 'file.md').write_text('# Heading\n\n- Item\n', encoding='utf-8')
    (tmp_path / 'file.po').write_text(
        '#: file.md:block 2 (unordered list)\n'
        'msgid "Item"\nmsgstr "Elemento"\n',
        encoding='utf-8',
    )

    output = markdown_to_pofile('file.md', po_filepath='file.po')
    assert output.find('Item').msgstr == 'Elemento'
    assert '#: file.md:b2-ul' in str(output)


def test_location_preserve_custom_reference(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / 'file.md').write_text('- Item\n', encoding='utf-8')
    (tmp_path / 'file.po').write_text(
        '#: project.yml:42\nmsgid "Item"\nmsgstr "Elemento"\n',
        encoding='utf-8',
    )

    output = markdown_to_pofile('file.md', po_filepath='file.po')
    item = output.find('Item')
    assert item.msgstr == 'Elemento'
    assert item.occurrences == [('project.yml', '42')]
