"""scripts/create-on-github.sh --private, looked at only: a made-up HOME and a stand-in gh that finds nothing."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

TEMPLATE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(TEMPLATE, "scripts", "create-on-github.sh")
LAY = os.path.join(TEMPLATE, "tools", "private_lane.py")


@unittest.skipUnless(os.path.isfile(LAY), "the script and the skeleton are calendar-template's own")
class PrivateLook(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = self.tmp.name
        bin_ = os.path.join(self.home, "bin")
        os.makedirs(bin_)
        with open(os.path.join(bin_, "gh"), "w") as fh:
            fh.write('#!/bin/sh\n[ "$1 $2" = "repo view" ] && exit 1\necho "gh was asked to change something" >&2; exit 9\n')
        os.chmod(os.path.join(bin_, "gh"), 0o755)
        self.env = dict(os.environ, HOME=self.home, PATH=bin_ + os.pathsep + os.environ["PATH"])

    def lay(self, org, public, dest):
        public, dest = os.path.join(self.home, public), os.path.join(self.home, dest)
        os.makedirs(public)
        shutil.copy2(os.path.join(TEMPLATE, "calendar.toml"), public)
        subprocess.run([sys.executable, "-I", LAY, org, "--calendar", public, "--dest", dest],
                       env=self.env, check=True, capture_output=True)

    def look(self, *args):
        return subprocess.run(["sh", SCRIPT, "--private", "--look", *args], env=self.env, capture_output=True, text=True)

    def test_beside_the_combined_view(self):
        self.lay("drasticstatic", "code/calendar", "code/calendar-private")
        for args in (["--combined"],):
            r = self.look(*args)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("would run: gh repo create drasticstatic/calendar-private --private", r.stdout)
            self.assertNotIn("--public", r.stdout)
        # the flags in the other order mean the same
        r = subprocess.run(["sh", SCRIPT, "--combined", "--private", "--look"], env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("drasticstatic/calendar-private from", r.stdout)

    def test_beside_a_homes_calendar(self):
        self.lay("some-home", "some-home/calendar", "some-home/calendar-private")
        r = self.look("some-home")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("would run: gh repo create some-home/calendar-private --private", r.stdout)

    def test_combined_takes_no_org(self):
        self.assertEqual(self.look("--combined", "some-home").returncode, 2)


if __name__ == "__main__":
    unittest.main()
