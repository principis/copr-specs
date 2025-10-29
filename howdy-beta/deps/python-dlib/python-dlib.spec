%global srcname     dlib
%global forgeurl    https://github.com/davisking/%{srcname}
%global commit      636c0bcd1e4f428d167699891bc12b404d2d1b41

Version:            19.24.8
%forgemeta

Name:           python-%{srcname}
Release:        1%{?dist}
Summary:        Python 3 interface to %{srcname}

License:    BSL-1.0
URL:        http://dlib.net
Source:     %{forgesource}
BuildArch:      noarch

BuildRequires:  python3-devel

%global _description %{expand:
Dlib is a general purpose cross-platform open source software library written
in the C++ programming language. This package contains Python 3 API for the
library.

%description %_description

%package -n     python3-%{srcname}
Summary:        %{summary}

%description -n python3-%{srcname} %_description

%prep
%forgeautosetup -p1

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{srcname}

%check

%files -n python3-%{srcname} -f %{pyproject_files}
%license LICENSE.txt
%doc README.md

%changelog
* Wed Oct 29 2025 Alex Shek <hms.starryfish@gmail.com> - 19.24.8-1
- Initial package.
