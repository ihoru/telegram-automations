from __future__ import annotations

import argparse

from telegram_automations.common import load_poll_context, parse_poll_link
from telegram_automations.polls.answer_filter import fetch_vote_snapshot
from telegram_automations.runtime import CommandRuntime, ErrorPolicy

ERROR_POLICY = ErrorPolicy()


def configure_parser(parser: argparse.ArgumentParser) -> None:
    parser.description = "Print the usernames of voters in a non-anonymous poll."
    parser.add_argument(
        "--poll-link", required=True, help="t.me link to the poll message"
    )


async def run(args: argparse.Namespace, runtime: CommandRuntime) -> int:
    location = parse_poll_link(args.poll_link)
    context = await load_poll_context(
        runtime.client, location.chat_ref, location.message_id
    )
    snapshot = await fetch_vote_snapshot(
        runtime.client, context.chat, context.message.id
    )
    for voter in snapshot.voters:
        if voter.username:
            print(f"@{voter.username}")
    return 0
