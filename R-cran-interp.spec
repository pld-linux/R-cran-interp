%define		fversion	%(echo %{version} |tr r -)
%define		modulename	interp
Summary:	Interpolation Methods
Name:		R-cran-%{modulename}
Version:	1.1r6
Release:	1
License:	GPL v2+
Group:		Applications/Math
Source0:	https://cran.r-project.org/src/contrib/%{modulename}_%{fversion}.tar.gz
# Source0-md5:	0a20ffc3aa94cc878b13df35ba09d432
URL:		https://cran.r-project.org/web/packages/interp/index.html
BuildRequires:	R >= 3.5.0
BuildRequires:	R-cran-Rcpp >= 0.12.9
BuildRequires:	R-cran-RcppEigen
BuildRequires:	R-cran-deldir
BuildRequires:	gcc-fortran
BuildRequires:	libstdc++-devel
Requires(post,postun):	R >= 3.5.0
Requires(post,postun):	perl-base
Requires(post,postun):	textutils
Requires:	R >= 3.5.0
Requires:	R-cran-Rcpp >= 0.12.9
Requires:	R-cran-deldir
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Bivariate data interpolation on regular and irregular grids, either
linear or using splines. It is intended to provide FOSS replacement
functions for the ACM licensed akima::interp and tripack::tri.mesh
functions.

%prep
%setup -q -c

%build
R CMD build --no-build-vignettes %{modulename}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/R/library/
R CMD INSTALL %{modulename} --library=$RPM_BUILD_ROOT%{_libdir}/R/library/

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc %{modulename}/DESCRIPTION
%{_libdir}/R/library/%{modulename}
