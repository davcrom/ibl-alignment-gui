import sys
import unittest
from unittest.mock import MagicMock, patch

from ibl_alignment_gui.app import main


class TestLaunchAppIbl(unittest.TestCase):
    def _run_with_argv(self, argv: list[str]) -> tuple[MagicMock, MagicMock]:
        with (
            patch.object(main.QtWidgets, 'QApplication'),
            patch.object(main, 'AlignmentGUIController') as mock_ctrl,
            patch.object(main, 'ONE') as mock_one,
            patch.object(sys, 'argv', argv),
        ):
            main.launch_app_ibl()
        return mock_one, mock_ctrl

    def test_cache_dir_instantiates_one_and_passes_it_through(self):
        mock_one, mock_ctrl = self._run_with_argv(
            ['alignment-gui-ibl', '--cache-dir', '/tmp/one-cache']
        )
        mock_one.assert_called_once_with(
            cache_dir='/tmp/one-cache',
            base_url='https://alyx.internationalbrainlab.org',
        )
        _, kwargs = mock_ctrl.call_args
        self.assertIs(kwargs['one'], mock_one.return_value)

    def test_alyx_url_flag_overrides_default(self):
        mock_one, _ = self._run_with_argv(
            [
                'alignment-gui-ibl',
                '--cache-dir', '/tmp/one-cache',
                '--alyx-url', 'https://custom.alyx',
            ]
        )
        mock_one.assert_called_once_with(
            cache_dir='/tmp/one-cache', base_url='https://custom.alyx'
        )

    def test_no_cache_dir_leaves_one_unconstructed(self):
        mock_one, mock_ctrl = self._run_with_argv(['alignment-gui-ibl'])
        mock_one.assert_not_called()
        _, kwargs = mock_ctrl.call_args
        self.assertIsNone(kwargs['one'])
