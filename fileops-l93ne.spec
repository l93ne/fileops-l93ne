Name: fileops-l93ne
Version: 1.0
Release: alt1
Summary: File operations with signal handling, tested by strace fault injection
License: GPL-3.0-or-later
Group: Development/Tools
Source: %name-%version.tar
BuildRequires: strace

%description
fileops performs a sequence of create/write/read/close operations,
logs its progress to a file and handles SIGUSR1 and SIGUSR2.
The test suite injects errors, return values and signals with strace.

%prep
%setup

%build
%make_build CFLAGS="%optflags"

%install
%makeinstall_std BINDIR=%_bindir

%check
make check

%files
%_bindir/fileops

%changelog
* Fri Dec 18 2026 l93ne <l93ne@altlinux.org> 1.0-alt1
- Initial build.
