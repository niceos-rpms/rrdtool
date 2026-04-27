# RU: Опции сборки (управляются через --with/--without).
# EN: Build options (controlled via --with/--without).
%bcond_without python3
%bcond_with    php
%bcond_without tcl
%bcond_without ruby
%bcond_without lua
%bcond_with    dbi

%global php_extdir %(php-config --extension-dir 2>/dev/null || echo %{_libdir}/php)

Name:           rrdtool
Version:        1.9.0
Release:        1%{?dist}
Summary:        Tool for working with RRD databases
Summary(ru):    Инструмент для работы с RRD-базами данных
License:        GPL-1.0-or-later AND GPL-2.0-or-later AND GPL-2.0-or-later WITH rrdtool-floss-exception-2.0 AND MIT AND LGPL-2.0-or-later AND LGPL-2.1-or-later AND BSD-Source-Code AND Snprintf AND BSD-3-Clause AND GPL-2.0-only AND LicenseRef-Fedora-Public-Domain AND GTKBook
URL:            https://oss.oetiker.ch/rrdtool/
Source0:        https://github.com/oetiker/rrdtool-1.x/releases/download/v%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gettext
BuildRequires:  gcc-c++
BuildRequires:  groff
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  sed
BuildRequires:  systemd-devel
BuildRequires:  systemd-rpm-macros

BuildRequires:  cairo-devel
BuildRequires:  freetype-devel
BuildRequires:  libpng-devel
BuildRequires:  libxml2-devel
BuildRequires:  pango-devel
BuildRequires:  zlib-devel

%if %{with dbi}
BuildRequires:  libdbi-devel
%endif

# RU: Perl bindings (RRDs).
# EN: Perl bindings (RRDs).
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Pod::Html)
BuildRequires:  perl-devel

%if %{with python3}
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
%endif

%if %{with php}
BuildRequires:  php-devel
%endif

%if %{with tcl}
BuildRequires:  tcl-devel
%endif

%if %{with ruby}
BuildRequires:  ruby
BuildRequires:  ruby-devel
%endif

%if %{with lua}
BuildRequires:  lua
BuildRequires:  lua-devel
%endif

Requires:       cairo
Requires:       dejavu-sans-mono-fonts
Requires:       libpng
Requires:       pango

%description
RRDtool is a system to store and display time-series data (for example network
bandwidth, temperature, or load averages). It stores data in a compact fixed-size
database and generates useful graphs and reports from it.

%description -l ru
RRDtool — система для хранения и отображения данных временных рядов (например,
пропускной способности сети, температуры или средней нагрузки). Данные
сохраняются в компактной базе фиксированного размера, а также строятся графики
и отчёты.

%package        -n rrd-cached
Summary:        RRDtool caching daemon (rrdcached)
Summary(ru):    Демон кэширования RRDtool (rrdcached)
Requires:       %{name} = %{version}-%{release}

%description -n rrd-cached
This package provides the rrdcached daemon and its systemd unit(s).

%description -l ru -n rrd-cached
Пакет содержит демон rrdcached и systemd-юниты для него.

%package        devel
Summary:        RRDtool development files
Summary(ru):    Файлы разработки RRDtool
Requires:       %{name} = %{version}-%{release}
Requires:       pkgconfig

%description -n %{name}-devel
Development headers and libraries for using RRDtool directly.

%description -l ru -n %{name}-devel
Заголовочные файлы и библиотеки для прямого использования RRDtool в приложениях.

%package        doc
Summary:        RRDtool documentation
Summary(ru):    Документация RRDtool
BuildArch:      noarch

%description -n %{name}-doc
Documentation and examples for RRDtool.

%description -l ru -n %{name}-doc
Документация и примеры использования RRDtool.

%package        perl
Summary:        Perl RRDtool bindings
Summary(ru):    Perl-привязки RRDtool
Requires:       %{name} = %{version}-%{release}
Provides:       perl-%{name} = %{version}-%{release}
Obsoletes:      perl-%{name} < %{version}-%{release}

%description -n %{name}-perl
Perl bindings for RRDtool (RRDs).

%description -l ru -n %{name}-perl
Perl-привязки для RRDtool (RRDs).

%if %{with python3}
%package        -n python3-rrdtool
Summary:        Python RRDtool bindings
Summary(ru):    Python-привязки RRDtool
Requires:       %{name} = %{version}-%{release}

%description -n python3-rrdtool
Python bindings for RRDtool.

%description -l ru -n python3-rrdtool
Python-привязки для RRDtool.
%endif

%if %{with php}
%package        php
Summary:        PHP RRDtool bindings
Summary(ru):    PHP-привязки RRDtool
Requires:       %{name} = %{version}-%{release}
Requires:       php

%description -n %{name}-php
RRDtool bindings for PHP.

%description -l ru -n %{name}-php
RRDtool-привязки для PHP.
%endif

%if %{with tcl}
%package        tcl
Summary:        Tcl RRDtool bindings
Summary(ru):    Tcl-привязки RRDtool
Requires:       %{name} = %{version}-%{release}
Requires:       tcl

%description -n %{name}-tcl
RRDtool bindings for Tcl.

%description -l ru -n %{name}-tcl
RRDtool-привязки для Tcl.
%endif

%if %{with ruby}
%package        ruby
Summary:        Ruby RRDtool bindings
Summary(ru):    Ruby-привязки RRDtool
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-ruby
RRDtool bindings for Ruby.

%description -l ru -n %{name}-ruby
RRDtool-привязки для Ruby.
%endif

%if %{with lua}
%package        lua
Summary:        Lua RRDtool bindings
Summary(ru):    Lua-привязки RRDtool
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-lua
RRDtool bindings for Lua.

%description -l ru -n %{name}-lua
RRDtool-привязки для Lua.
%endif

%prep
%autosetup -n %{name}-%{version}

# RU: Исправление поиска python sitearch на lib64.
# EN: Fix python sitearch lookup to prefer lib64.
sed -i 's|get_python_lib(0,0,prefix|get_python_lib(1,0,prefix|g' configure || :

# RU: Perl 5.10 не любит длинные версии — приводим к короткой (совместимость со старыми патчами).
# EN: Perl 5.10 dislikes long versions — shorten (compat with older patches).
perl -pi -e 's|1\.299907080300|1.29990708|g' bindings/perl-shared/RRDs.pm bindings/perl-piped/RRDp.pm 2>/dev/null || :

%build
./bootstrap

%configure \
    --disable-rpath \
    --disable-static \
    --with-pic \
    --with-perl-options='INSTALLDIRS="vendor"' \
%if %{with tcl}
    --enable-tcl-site \
    --with-tcllib=%{_libdir} \
%else
    --disable-tcl \
%endif
%if %{with python3}
    --enable-python \
%else
    --disable-python \
%endif
%if %{with ruby}
    --enable-ruby \
%else
    --disable-ruby \
%endif
%if %{with lua}
    --enable-lua \
%else
    --disable-lua \
%endif
%if %{with dbi}
    --enable-libdbi \
%else
    --disable-libdbi \
%endif
    --with-systemdsystemunitdir=%{_unitdir}

# RU: Чистим rpath в perl-shared.
# EN: Strip rpath flags from perl-shared build.
perl -pi -e 's|-Wl,--rpath -Wl,\\$rp||g' bindings/perl-shared/Makefile.PL || :

%make_build

%if %{with python3}
pushd bindings/python
%py3_build
popd
%endif

%if %{with php}
pushd bindings/php
%make_build
popd
%endif

%install
%make_install

# RU: Proxmox реально использует /var/lib/rrdcached/db (и journal рядом).
# EN: Proxmox uses /var/lib/rrdcached/db (and journal alongside).
install -d -m 3775 %{buildroot}%{_localstatedir}/lib/rrdcached
install -d -m 3775 %{buildroot}%{_localstatedir}/lib/rrdcached/db
install -d -m 3775 %{buildroot}%{_localstatedir}/lib/rrdcached/journal

# RU: sysconfig-шаблон в “redhat-стиле”, источник есть в апстриме (etc/rrdcached-default-redhat).
# EN: Red Hat-style sysconfig template from upstream (etc/rrdcached-default-redhat).
if [ -f etc/rrdcached-default-redhat ]; then
    install -D -m 0644 etc/rrdcached-default-redhat %{buildroot}%{_sysconfdir}/sysconfig/rrdcached
fi

# RU: Убираем лишнее и мусор.
# EN: Remove unneeded files and build junk.
find %{buildroot} -type f -name '*.a'          -delete
find %{buildroot} -type f -name '*.la'         -delete
find %{buildroot} -type f -name '.packlist'    -delete
find %{buildroot} -type f -name 'perllocal.pod' -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

# RU: Пытаемся избегать автозависимостей от примеров.
# EN: Try to avoid auto-deps from examples.
find %{buildroot}%{_datadir}/%{name}/examples -type f -exec chmod 0644 {} \; 2>/dev/null || :

%if %{with python3}
pushd bindings/python
%py3_install
popd
%endif

%{_fixperms} %{buildroot}/*

%find_lang %{name}

%check
%if %{with php}
# RU: Минимальная проверка загрузки расширения PHP (без сети).
# EN: Minimal PHP extension load check (offline).
LD_LIBRARY_PATH=%{buildroot}%{_libdir} php -n \
    -d extension_dir=%{buildroot}%{php_extdir} \
    -d extension=rrdtool.so -m | grep -qi rrdtool
%endif

# RU: ldconfig остаётся в основном пакете (там librrd.so.*).
# EN: ldconfig stays in the main package (it ships librrd.so.*).
%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

# RU: Управление systemd уходит в rrd-cached.
# EN: systemd integration is handled by rrd-cached.
%post -n rrd-cached
%systemd_post rrdcached.service
%systemd_post rrdcached.socket

%preun -n rrd-cached
%systemd_preun rrdcached.service
%systemd_preun rrdcached.socket

%postun -n rrd-cached
%systemd_postun_with_restart rrdcached.service
%systemd_postun_with_restart rrdcached.socket

%files -f %{name}.lang
%license LICENSE
%doc CONTRIBUTORS COPYRIGHT TODO NEWS CHANGES THREADS
# RU: ВАЖНО: rrdcached уехал в rrd-cached.
# EN: IMPORTANT: rrdcached is shipped in rrd-cached.
%exclude %{_bindir}/rrdcached
%{_bindir}/*
%{_libdir}/*.so.*
# RU: Юниты тоже уехали в rrd-cached (их НЕ должно быть в основном пакете).
# EN: Units are shipped in rrd-cached (they must NOT be in the main package).
%{_datadir}/%{name}
%{_mandir}/man1/*
%{_mandir}/man3/lib*.3*
# RU: Этот docdir логически относится к -doc, но перенос изменит состав подпакетов — оставляем как в исходнике.
# EN: This docdir logically belongs to -doc, but moving it would change subpackage contents — keep as-is.
%{_datadir}/doc/rrdtool-*/*

%files -n rrd-cached
%{_bindir}/rrdcached
%{_unitdir}/rrdcached.service
%{_unitdir}/rrdcached.socket
%config(noreplace) %{_sysconfdir}/sysconfig/rrdcached
%attr(3775,root,root) %dir %{_localstatedir}/lib/rrdcached
%attr(3775,root,root) %dir %{_localstatedir}/lib/rrdcached/db
%attr(3775,root,root) %dir %{_localstatedir}/lib/rrdcached/journal

%files devel
%{_includedir}/*.h
%{_libdir}/lib*.so
%{_libdir}/pkgconfig/*.pc

%files doc
%doc examples doc/*.txt doc/*.html

%files perl
%{_mandir}/man3/*
# RU: У RRDtool обычно .pm лежат в vendorlib, а auto/*.so — в vendorarch.
# EN: RRDtool typically installs .pm into vendorlib and auto/*.so into vendorarch.
%{perl_vendorlib}/*.pm
%attr(0755,root,root) %{perl_vendorarch}/auto/RRDs/

%if %{with python3}
%files -n python3-rrdtool
%doc bindings/python/COPYING bindings/python/README.md
%{python3_sitearch}/rrdtool*.so
%{python3_sitearch}/rrdtool-*.egg-info
%endif

%if %{with php}
%files php
%doc bindings/php/README*
%{php_extdir}/rrdtool.so
%endif

%if %{with tcl}
%files tcl
%doc bindings/tcl/README
%{_libdir}/tclrrd*.so
%{_libdir}/rrdtool/*.tcl
%endif

%if %{with ruby}
%files ruby
%doc bindings/ruby/README
%endif

%if %{with lua}
%files lua
%doc bindings/lua/README
%{_libdir}/lua/*/*
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.9.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
