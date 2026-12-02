%define debug_package %{nil}

Name:		cowpatty
Summary:	Brute-force dictionary attack against WPA-PSK
Version:	4.8
Release:	1
Source0:	https://github.com/joswr1ght/cowpatty/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tgz
Patch0:		cowpatty-4.8-parallel-build.patch
Group:		Networking/Other
URL:		https://github.com/joswr1ght/cowpatty
BuildRequires:	make
BuildRequires:	pkgconfig(openssl)
BuildRequires:	pkgconfig(libpcap)
License:	GPLv2

%description
coWPAtty is designed to audit the pre-shared key (PSK) selection for WPA
networks based on the TKIP protocol. Supply a libpcap file that includes the
TKIP four-way handshake to mount an offline dictionary attack with a supplied
wordlist.

%prep
%setup -q
%autopatch -p1

%build
%make CFLAGS="-DOPENSSL"

%install
# make install is broken
install -D -pm 755 cowpatty %{buildroot}%{_bindir}/%{name}
install -D -pm 755 genpmk %{buildroot}%{_bindir}/genpmk

%files 
%doc AUTHORS COPYING README FAQ TODO CHANGELOG
%{_bindir}/*
