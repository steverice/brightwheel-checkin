"""The school code in the built shortcut: how it is drawn back as a QR code."""

from __future__ import annotations

import build_shortcuts

LINK_PREFIX = "https://schools.mybrightwheel.com/quick-scan-check-in?secret="


def _actions(identifier: str) -> list[dict]:
    _name, doc = build_shortcuts.build()
    return [
        a["WFWorkflowActionParameters"]
        for a in doc["WFWorkflowActions"]
        if a["WFWorkflowActionIdentifier"] == identifier
    ]


def test_the_shown_qr_code_is_the_link_a_phone_camera_can_open():
    """Whichever form is stored, the QR drawn is the https link, not the stored string."""
    (barcode,) = _actions("is.workflow.actions.generatebarcode")
    text = barcode["WFText"]["Value"]
    assert text["string"].startswith(LINK_PREFIX), f"QR text is {text['string']!r}"
    assert "&school_id=" in text["string"]
    names = [a["VariableName"] for a in text["attachmentsByRange"].values()]
    assert sorted(names) == ["Shown School Id", "Shown Secret"]
