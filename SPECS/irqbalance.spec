Name:           irqbalance
Version:        1.9.5
Release:        1%{?dist}
Summary:        IRQ balancing for multi-core systems
Summary(ru):    Балансировка прерываний для многоядерных систем
License:        GPL-2.0-only
URL:            https://github.com/Irqbalance/irqbalance

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Источник задан локальным архивом, как в исходном spec.
# EN: Source is a local tarball, as in the original spec.
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  glib-devel
BuildRequires:  numactl-devel
BuildRequires:  systemd-devel

Requires:       glib
Requires:       numactl-libs
Requires:       systemd

%description
irqbalance is a utility that distributes hardware interrupts across CPUs in multi-core/multi-CPU
systems. By spreading interrupt handling more evenly, it can improve overall performance,
especially on servers and workstations.

%description -l ru
irqbalance — утилита для распределения аппаратных прерываний по процессорам в многоядерных/многопроцессорных
системах. Равномерное распределение обработки прерываний помогает повысить общую производительность,
особенно на серверах и рабочих станциях.

%prep
%autosetup -p1

%build
sed -i 's/libsystemd-journal/libsystemd/' configure.ac
sh ./autogen.sh

%configure \
    --disable-static \
    --with-systemd
%make_build

%install
%make_install %{?_smp_mflags}

install -D -m 0644 misc/irqbalance.env %{buildroot}%{_sysconfdir}/sysconfig/irqbalance
sed -i 's#/path/to/irqbalance.env#%{_sysconfdir}/sysconfig/irqbalance#' misc/irqbalance.service

mkdir -p %{buildroot}%{_unitdir}
install -D -m 0644 misc/irqbalance.service %{buildroot}%{_unitdir}/irqbalance.service

%if 0%{?with_check}
%check
make -k check %{?_smp_mflags} |& tee %{_specdir}/%{name}-check-log || %{nocheck}
%endif

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun_with_restart %{name}.service

%files
%defattr(-,root,root,-)
%{_sbindir}/*
%{_unitdir}/*
%{_datadir}/*
%config(noreplace) %{_sysconfdir}/*
%exclude %dir %{_libdir}/debug

%changelog
* Sun May 10 2026 NiceOS Team <support@niceos.ru> - 1.9.5-1
- EN: * Update irqbalance to 1.9.5.
* Upstream release adds Meson build support and several bugfixes/hardening updates.
* Validate systemd unit, EnvironmentFile handling, and build flow in NiceOS before merge.
- RU: * Обновление irqbalance до версии 1.9.5.
* В upstream-релизе добавлена поддержка сборки через Meson и несколько исправлений/улучшений надёжности.
* Перед включением в NiceOS требуется проверить systemd-юнит, обработку EnvironmentFile и текущий сценарий сборки.


* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.9.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
