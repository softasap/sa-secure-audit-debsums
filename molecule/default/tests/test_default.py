import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_debsums_package_installed(host):
    pkg = host.package('debsums')

    assert pkg.is_installed


def test_debsums_binary_present(host):
    debsums = host.file('/usr/bin/debsums')

    assert debsums.exists
    assert debsums.user == 'root'
    assert debsums.mode == 0o755


# NOTE: testinfra tests run via `pytest` against the molecule inventory.
# They require the paramiko package (in pyproject.toml) and resolvable
# SSH targets — prefer the ansible verifier (verify.yml) which runs
# inside the molecule inventory context.
