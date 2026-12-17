from labrent.cli import main


def test_main_prints_product_name(capsys):
    main()
    output = capsys.readouterr().out
    assert "LabRent" in output