%define pypi_name chaospy

%def_with check

Name: python3-module-%pypi_name
Version: 4.3.21
Release: alt1
Summary: Toolbox for performing uncertainty quantification using polynomial chaos expansions
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/chaospy/
Vcs: https://github.com/jonathf/chaospy.git
BuildArch: noarch
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-numpy
BuildRequires: python3-module-scipy
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

%if_with check

BuildRequires: python3-module-pytest
BuildRequires: python3-module-scikit-learn
BuildRequires: python3-module-numpoly
%endif


%description

Chaospy is a numerical toolbox designed for performing uncertainty
quantification through polynomial chaos expansions and advanced Monte
Carlo methods implemented in Python. It includes a comprehensive suite
of tools for low-discrepancy sampling, quadrature creation, polynomial
manipulations, and much more.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc README.rst
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Thu Nov 27 2025 Olga Kamaeva <olkmv@altlinux.org> 4.3.21-alt1
- Initial build for ALT
