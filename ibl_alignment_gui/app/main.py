import argparse

from qtpy import QtWidgets

from ibl_alignment_gui.app.app_controller import AlignmentGUIController
from one.api import ONE


def launch_app() -> None:
    """Launch the alignment GUI application in offline mode with optional YAML file."""
    parser = argparse.ArgumentParser()

    parser.add_argument('-y', '--yaml', required=False, type=str, help='Path to the YAML file')

    args = parser.parse_args()

    app = QtWidgets.QApplication([])
    mainapp = AlignmentGUIController(offline=True, csv=None, yaml=args.yaml)
    mainapp.view.show()
    app.exec_()


def launch_app_ibl() -> None:
    """Launch the alignment GUI application in IBL mode with optional CSV file."""
    parser = argparse.ArgumentParser()

    parser.add_argument('-c', '--csv', required=False, type=str, help='Path to the CSV file')
    parser.add_argument(
        '--cache-dir',
        required=False,
        type=str,
        help='ONE cache dir override for this run; does not modify ~/.one/ params',
    )
    parser.add_argument(
        '--alyx-url',
        required=False,
        type=str,
        default='https://alyx.internationalbrainlab.org',
        help='Alyx base URL; used only when --cache-dir is given',
    )

    args = parser.parse_args()

    one = (
        ONE(cache_dir=args.cache_dir, base_url=args.alyx_url) if args.cache_dir else None
    )

    app = QtWidgets.QApplication([])
    mainapp = AlignmentGUIController(offline=False, csv=args.csv, yaml=None, one=one)
    mainapp.view.show()
    app.exec_()


if __name__ == '__main__':
    launch_app()
