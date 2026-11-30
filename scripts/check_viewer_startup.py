"""Real Manager + Viewer processes and viewer second-launch activation."""
import argparse
import json
from pathlib import Path
import tempfile
from check_startup import Harness


def prepare_viewer_profile(root):
    folder = root/'profile/EDPD-Betekinto'
    folder.mkdir(parents=True, exist_ok=True)
    (folder/'settings.json').write_text(json.dumps({'source':str(root/'source')}), encoding='utf-8')


def verify(manager_command, viewer_command, root):
    manager = Harness(manager_command, root)
    viewer = Harness(viewer_command, root)
    # Distinct identities exactly as the production applications use.
    manager.namespace, viewer.namespace = 'manager-v1', 'viewer-v1'
    prepare_viewer_profile(root)
    try:
        first = manager.start('manager', lifetime=8000)
        manager.loaded(first)
        other = viewer.start('viewer', lifetime=5000)
        viewer.loaded(other, 'EPDB Betekintő')
        assert first[0].poll() is None and other[0].poll() is None
        if __import__('os').name == 'nt':
            assert manager.native_main_windows()==[first[0].pid]
            assert viewer.native_main_windows()==[other[0].pid]
        second = viewer.start('viewer-second')
        peer = viewer.wait(second, lambda r:r.get('outcome')=='secondary')
        assert peer['peer_state'] in ('main_visible','activation_requested'), peer
        viewer.finish(second)
        assert other[0].poll() is None
        viewer.finish(other)
        manager.finish(first)
        return {'passed':True, 'checks':['manager_and_viewer_visible_together',
                'viewer_second_launch_activates_existing', 'clean_shutdown']}
    finally:
        viewer.close();manager.close()


def verify_cross_version(current, legacy, name, root):
    harness = Harness(current, root)
    harness.namespace = ''  # Let each binary choose its production namespace.
    if name == 'Betekintő':
        prepare_viewer_profile(root)
    try:
        for prefix, primary, secondary, display_name in (
            ('old-first', legacy, current, f'EDPD {name}'),
            ('new-first', current, legacy, f'EPDB {name}'),
        ):
            first = harness.start(prefix + '-primary', command=primary, lifetime=5000)
            harness.loaded(first, display_name)
            second = harness.start(prefix + '-secondary', command=secondary)
            peer = harness.wait(second, lambda report: report.get('outcome') == 'secondary')
            assert peer['peer_state'] in ('main_visible', 'activation_requested'), peer
            assert first[0].poll() is None
            harness.finish(second)
            harness.finish(first)
    finally:
        harness.close()


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--manager',type=Path,required=True)
    parser.add_argument('--viewer',type=Path,required=True)
    parser.add_argument('--report',type=Path,required=True)
    parser.add_argument('--legacy-manager', type=Path, required=True)
    parser.add_argument('--legacy-viewer', type=Path, required=True)
    args=parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='edpd-dual-startup-') as tmp:
        root = Path(tmp)
        manager = [str(args.manager.resolve())]
        viewer = [str(args.viewer.resolve())]
        result = verify(manager, viewer, root)
        for current, legacy, name in ((manager, args.legacy_manager, 'Menedzser'),
                                      (viewer, args.legacy_viewer, 'Betekintő')):
            verify_cross_version(current, [str(legacy.resolve())], name, root / name)
            result['checks'].append(f'mixed_old_new_{name}_both_directions')
    args.report.write_text(json.dumps(result,indent=2),encoding='utf-8')
