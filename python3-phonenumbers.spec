%define		module	phonenumbers
Summary:	Python library for parsing, formatting and validating international phone numbers
Name:		python3-%{module}
Version:	9.0.43
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/phonenumbers/
Source0:	https://files.pythonhosted.org/packages/source/p/phonenumbers/%{module}-%{version}.tar.gz
# Source0-md5:	e90baf124690b38108dc8a4fa5139728
URL:		https://github.com/daviddrysdale/python-phonenumbers
BuildRequires:	python3-modules >= 1:3.2
BuildRequires:	python3-setuptools
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-modules >= 1:3.2
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Python version of Google's common library for parsing, formatting,
storing and validating international phone numbers.

%prep
%setup -q -n %{module}-%{version}

%build
%py3_build

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%{py3_sitescriptdir}/phonenumbers
%{py3_sitescriptdir}/phonenumbers-%{version}-py*.egg-info
