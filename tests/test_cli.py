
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


def test_projectile_simulation_cli(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        [
            "inventio",
            "--simulate", "projectile",
            "--velocity", "20",
            "--angle", "45",
        ],
    )

    main()

    output = capsys.readouterr().out

    assert "Flight time: 2.884 s" in output
    assert "Maximum height: 10.197 m" in output
    assert "Horizontal range: 40.789 m" in output


def test_projectile_simulation_with_plot(
    monkeypatch, capsys, tmp_path
):
    from inventio import __main__ as cli

    output_file = tmp_path / "trajectory.png"

    def fake_plot(result):
        output_file.write_bytes(b"test image")
        return output_file

    monkeypatch.setattr(cli, "plot_projectile_trajectory", fake_plot)

    monkeypatch.setattr(
        "sys.argv",
        [
            "inventio",
            "--simulate", "projectile",
            "--velocity", "20",
            "--angle", "45",
            "--plot",
        ],
    )

    main()

    output = capsys.readouterr().out

    assert "Trajectory graph saved:" in output
    assert output_file.exists()


def test_projectile_simulation_requires_arguments(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["inventio", "--simulate", "projectile"],
    )

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2
