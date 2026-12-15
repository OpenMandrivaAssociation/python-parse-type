Name:		python-parse-type
Version:	0.6.6
Release:	1
Source0:	https://files.pythonhosted.org/packages/source/p/parse-type/parse_type-%{version}.tar.gz
Summary:	Simplifies to build parse types based on the parse module
URL:		https://pypi.org/project/parse-type/
License:	MIT
Group:		Development/Python
BuildRequires:	python
BuildRequires:  python%{pyver}dist(pip)
BuildRequires:  python%{pyver}dist(setuptools)
BuildRequires:  python%{pyver}dist(setuptools-scm)
BuildRequires:  python%{pyver}dist(wheel)
BuildRequires:  python%{pyver}dist(parse)
BuildRequires:  python%{pyver}dist(six)

BuildSystem:	python
BuildArch:	noarch

%description
Simplifies to build parse types based on the parse module

%files
%{py_sitedir}/parse_type
%{py_sitedir}/parse_type-*.*-info
