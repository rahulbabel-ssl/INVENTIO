import pytest

from inventio.__main__ import main


def test_force_calculation(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["inventio", "--calculate", "force",
         "--mass", "10", "--acceleration", "5"],
    )

    main()
    assert "50.0 N" in capsys.readouterr().out


def test_weight_calculation(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["inventio", "--calculate", "weight", "--mass", "2",
         "--gravity", "9.8"],
    )

    main()
    assert "19.6 N" in capsys.readouterr().out


def test_kinetic_energy_calculation(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["inventio", "--calculate", "kinetic-energy",
         "--mass", "2", "--velocity", "3"],
    )

    main()
    assert "9.0 J" in capsys.readouterr().out


def test_spring_force_calculation(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["inventio", "--calculate", "spring-force",
         "--spring-constant", "100", "--displacement", "0.05"],
    )

    main()
    assert "-5.0 N" in capsys.readouterr().out


def test_missing_calculation_arguments(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["inventio", "--calculate", "force", "--mass", "10"],
    )

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2
