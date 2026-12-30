"""Markdown related utilities for mdpo."""


LINK_REFERENCE_REGEX = (
    r'^\[([^\]]+)\]:\s+<?([^\s>]+)>?\s*["\'\(]?([^"\'\)]+)?'
)


def parse_link_references(content):
    """Parses link references found in a Markdown content.

    Args:
        content (str): Markdown content to be parsed.

    Returns:
        list: Tuples with 3 values, target, href and title for each link
        reference.
    """
    return collect_link_references(content, {})[0]


def collect_link_references(content, command_aliases):
    """Return all definitions and the subset excluded from translation.

    MD4C resolves references without emitting definition events. Track the
    command state where each definition appears rather than using the state
    at the end of the document, when we actually emit the definitions.
    """
    import re

    from mdpo.command import parse_mdpo_html_command

    link_reference_re = re.compile(LINK_REFERENCE_REGEX)
    fence_re = re.compile(r'^ {0,3}(`{3,}|~{3,})')
    references = []
    disabled = set()
    disable = False
    fence = None
    for line in content.splitlines():
        stripped = line.strip()
        marker = fence_re.match(line)
        if fence:
            if marker and stripped == marker[1] and stripped.startswith(fence):
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue

        if stripped.startswith('<!--') and not line.startswith(('    ', '\t')):
            command, _ = parse_mdpo_html_command(stripped)
            command = command_aliases.get(command, command)
            if command in ('mdpo-disable', 'mdpo-enable'):
                disable = command == 'mdpo-disable'
        elif stripped.startswith('['):
            match = link_reference_re.match(stripped)
            if match:
                definition = match.groups()
                references.append(definition)
                if disable:
                    disabled.add(definition)
    return references, disabled


def render_link_reference(references, text, details):
    """Recover a reference link from its text and MD4C span details.

    MD4C exposes the destination and title but not the original label. Prefer
    a matching shortcut over the first definition sharing the destination.
    """
    if not references:
        return None
    href = details['href'][0][1]
    title = details['title'][0][1] if details['title'] else None
    fallback = None
    for target, url, ref_title in references:
        if href != url or title != ref_title:
            continue
        if target.casefold() == text.casefold():
            return f'[{text}]'
        if fallback is None:
            fallback = target
    if fallback is not None:
        return f'[{text}][{fallback}]'
    return None


def solve_link_reference_targets(translations):
    """Solve link reference targets in markdown blocks.

    Given a dictionary of msgid/msgstr translations, those link references
    targets will be resolved and returned in a new dictionary.

    Args:
        translations (dict): Mapping of msgid-msgstr entries from which
            the resolved translations will be extracted.

    Returns:
        dict: New created messages with solved link reference targets.
    """
    import re

    link_refereced_link_re = re.compile(r'\[([^\]]+)\]\[([^\]\s]+)\]')
    link_reference_re = re.compile(LINK_REFERENCE_REGEX)

    solutions = {}

    # dictionary with defined link references and their targets
    link_references_text_targets = []

    # compound by dictionaries with `original_msgid`, `original_msgstr` and
    # `link_reference_matchs`
    msgid_msgstrs_with_links = []

    # discover link reference definitions
    for msgid, msgstr in translations.items():
        if msgid.startswith('['):  # filter for performance improvement
            msgid_match = re.search(link_reference_re, msgid.lstrip(' '))
            if msgid_match:
                msgstr_match = re.search(link_reference_re, msgstr.lstrip(' '))
                if msgstr_match:
                    link_references_text_targets.append((
                        msgid_match.groups(),
                        msgstr_match.groups(),
                    ))
        msgid_matchs = re.findall(link_refereced_link_re, msgid)
        if msgid_matchs:
            msgstr_matchs = re.findall(link_refereced_link_re, msgstr)
            if msgstr_matchs:
                msgid_msgstrs_with_links.append((
                    msgid, msgstr, msgid_matchs, msgstr_matchs,
                ))

    # original msgid, original msgstr,
    # msgid link reference matchs, msgstr link reference matchs
    for (
            orig_msgid, orig_msgstr, msgid_linkr_groups, msgstr_linkr_groups,
    ) in msgid_msgstrs_with_links:
        # search if msgid and link reference matchs are inside
        # `link_references_text_targets`
        #
        # if so, replace in original messages link referenced targets with
        # real targets and store them in solutions
        new_msgid, new_msgstr = (None, None)

        for msgid_linkr_group in msgid_linkr_groups:
            for link_reference_text_targets in link_references_text_targets:

                if link_reference_text_targets[0][0] == msgid_linkr_group[1]:
                    replacer = (
                        f'[{msgid_linkr_group[0]}][{msgid_linkr_group[1]}]'
                    )
                    replacement = (
                        f'[{msgid_linkr_group[0]}]'
                        f'({link_reference_text_targets[0][1]})'
                    )

                    if new_msgid is None:
                        # first referenced link replacement in msgid
                        new_msgid = orig_msgid.replace(replacer, replacement)
                    else:
                        # consecutive referenced link replacements in msgid
                        new_msgid = new_msgid.replace(replacer, replacement)
                    break

        # the same game as above, but now for msgstrs

        for msgstr_linkr_group in msgstr_linkr_groups:
            for link_reference_text_targets in link_references_text_targets:

                if link_reference_text_targets[1][0] == msgstr_linkr_group[1]:
                    replacer = (
                        f'[{msgstr_linkr_group[0]}][{msgstr_linkr_group[1]}]'
                    )
                    replacement = (
                        f'[{msgstr_linkr_group[0]}]'
                        f'({link_reference_text_targets[1][1]})'
                    )

                    if new_msgstr is None:
                        # first referenced link replacement in msgid
                        new_msgstr = orig_msgstr.replace(replacer, replacement)
                    else:
                        # consecutive referenced link replacements in msgid
                        new_msgstr = new_msgstr.replace(replacer, replacement)
                    break

        # store in solutions
        solutions[new_msgid] = new_msgstr

    return solutions
