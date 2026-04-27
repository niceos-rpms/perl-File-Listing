# RU: Не предоставляем приватные модули.
# EN: Do not provide private modules.
%global __provides_exclude %{?__provides_exclude:%{__provides_exclude}|}^perl\\(File::Listing::

Name:           perl-File-Listing
Version:        6.16
Release:        1%{?dist}
Summary:        Parse directory listing
Summary(ru):    Разбор листингов каталогов

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/File-Listing
Source0:        https://cpan.metacpan.org/authors/id/P/PL/PLICEASE/File-Listing-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(HTTP::Date)
BuildRequires:  perl(Test::More) >= 0.98

Conflicts:      perl-libwww-perl < 6

%{?perl_default_filter}

%description
This module exports a single function, parse_dir(), which can be used to parse
directory listings.

%description -l ru
Модуль экспортирует одну функцию parse_dir(), предназначенную для разбора
листингов каталогов.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       perl(Test::Harness)

%description -n %{name}-tests
Tests from %{name}. Execute them with "%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Тесты из %{name}. Запускайте их командой "%{_libexecdir}/%{name}/test".

%prep
%autosetup -n File-Listing-%{version}

# RU: Помогаем генераторам распознать Perl-скрипты в тестах.
# EN: Help generators recognize Perl scripts in tests.
for F in t/*.t; do
    %{__perl} -i -MConfig -ple 'print $Config{startperl} if $. == 1 && !s{\A#!.*perl\b}{$Config{startperl}}' "$F"
    chmod 0755 "$F"
done

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

# RU: Устанавливаем тесты.
# EN: Install tests.
install -d %{buildroot}%{_libexecdir}/%{name}
cp -a t corpus %{buildroot}%{_libexecdir}/%{name}/

cat > %{buildroot}%{_libexecdir}/%{name}/test <<'EOF'
#!/bin/sh
cd %{_libexecdir}/%{name} && exec prove -I . -j "$(getconf _NPROCESSORS_ONLN)"
EOF
chmod 0755 %{buildroot}%{_libexecdir}/%{name}/test

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%files tests
%{_libexecdir}/%{name}

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 6.16-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
