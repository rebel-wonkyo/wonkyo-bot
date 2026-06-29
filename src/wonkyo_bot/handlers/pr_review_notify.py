"""Approval-notification port for the `pr_review` handler.

When the operator routes approvals through Slack instead of letting the bot
self-APPROVE on GitHub (`[handlers.pr_review].approval_via_slack`), an
approval-worthy review posts as a COMMENT and the operator gets a Slack message
with the PR link to approve by hand. The handler depends on the
`ApprovalNotifier` protocol (DIP); the Slack-backed implementation lives here so
the handler never imports the Slack adapter directly.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable

from wonkyo_bot.infra.slack import SlackClient


@runtime_checkable
class ApprovalNotifier(Protocol):
    """Notifies the operator that a PR is ready for their manual approval."""

    async def notify_ready_for_approval(
        self, *, repo: str, pr_number: int, head_sha: str
    ) -> None: ...


@dataclass(slots=True)
class SlackApprovalNotifier:
    """`ApprovalNotifier` that posts to a Slack channel the operator watches.

    A channel (not a DM) so it works with the bot's existing `chat:write`
    scopes — the bot must be a member of `channel_id` (private channels) or the
    channel must be public (`chat:write.public`). The channel-allowlist guard in
    `SlackClient.post_message` is the boot-validated safety net.
    """

    slack: SlackClient
    channel_id: str

    async def notify_ready_for_approval(self, *, repo: str, pr_number: int, head_sha: str) -> None:
        url = f"https://github.com/{repo}/pull/{pr_number}"
        text = (
            "✅ 리뷰 통과 — 승인 대기\n"
            f"{repo} #{pr_number} @ {head_sha[:7]}\n"
            f"{url}\n"
            "봇이 COMMENT 리뷰를 남겼습니다. 동의하면 직접 APPROVE 해주세요."
        )
        await self.slack.post_message(self.channel_id, text)


__all__ = ["ApprovalNotifier", "SlackApprovalNotifier"]
