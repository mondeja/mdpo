import os

import pytest

from mdpo.cli import parse_command_aliases_cli_arguments
from mdpo.mdpo2html.__main__ import run as run_mdpo2html
from mdpo.po2md.__main__ import run as run_po2md


@pytest.mark.parametrize(
    ('command_aliases', 'expected_result'),
    (
        pytest.param(
            ['foo:bar'],
            {'foo': 'bar'},
            id='foo:bar-{"foo": "bar"}',
        ),
        pytest.param(
            ['foo:bar', r'baz\\::qux'],
            {'foo': 'bar', 'baz:': 'qux'},
            id=r'foo:bar,baz\\::qux-{"foo": "bar", "baz:": "qux"}',
        ),
        pytest.param(
            ['foobar'],
            (
                "The value 'foobar' passed to argument --command-alias"
                " can't be parsed. Please, separate the pair"
                " '<custom-command:mdpo-command>' with a ':' character.\n"
            ),
            id='foobar-error: unparsed alias resolution',
        ),
        pytest.param(
            ['foo:bar', 'foo:baz'],
            (
                "Multiple resolutions for 'foo' alias passed to"
                ' --command-alias arguments.\n'
            ),
            id='foo:bar,foo:baz-error: multiple resolutions for alias',
        ),
    ),
)
def test_parse_command_aliases_cli_arguments(
    command_aliases,
    expected_result,
    capsys,
):

    if isinstance(expected_result, str):  # stderr expected
        with pytest.raises(SystemExit):
            parse_command_aliases_cli_arguments(command_aliases)
        stdout, stderr = capsys.readouterr()
        assert stderr == expected_result
        assert stdout == ''
    else:
        assert parse_command_aliases_cli_arguments(
            command_aliases,
        ) == expected_result


@pytest.mark.parametrize(
    'run', (run_po2md, run_mdpo2html), ids=('po2md', 'mdpo2html'),
)
@pytest.mark.parametrize(
    ('flag', 'entry', 'code', 'message', 'line'),
    (
        (
            '--no-obsolete', '#~ msgid "Old"\n#~ msgstr "Viejo"\n',
            3, 'obsolete entry', 5,
        ),
        (
            '--no-fuzzy', '#, fuzzy\nmsgid "New"\nmsgstr "Nuevo"\n',
            4, 'fuzzy entry', 5,
        ),
        (
            '--no-empty-msgstr', 'msgid "New"\nmsgstr ""\n',
            5, 'empty msgstr', 6,
        ),
    ),
)
def test_translation_po_checks(
    run, flag, entry, code, message, line, tmp_dir, capsys,
):
    header = '#\nmsgid ""\nmsgstr ""\n\n'
    with tmp_dir([
        ('valid.po', header + 'msgid "Hello"\nmsgstr "Hola"\n'),
        ('invalid.po', header + entry),
    ]) as (directory, _, invalid):
        args = ['Hello', flag, '-p', os.path.join(directory, '*.po')]
        _, exitcode = run(args)
        assert exitcode == code
        assert capsys.readouterr().err == (
            f'Found {message} at {invalid}:{line}\n'
        )

        _, exitcode = run([*args, '--ignore', invalid])
        assert exitcode == 0
        assert capsys.readouterr().err == ''
