from sidequest_timer.cli import build_parser


def test_help_text_mentions_side_quests(capsys):
    parser = build_parser()
    parser.parse_args(["--help"])
    captured = capsys.readouterr()
    assert "side quests" in captured.out

