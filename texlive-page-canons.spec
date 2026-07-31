%global tl_name page-canons
%global tl_revision 79829

Name:		texlive-%{tl_name}
Epoch:		1
Version:	3.9.4
Release:	%{tl_revision}.1
Summary:	Classical page-layout canons with margin-note support
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/page-canons
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/page-canons.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/page-canons.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package implements classical page-layout canons with in-house
margin-note and sidenote support. Its only declared runtime dependency
is geometry; all other functionality is self-contained. Inclusions: four
margin modes (symmetric, antisymmetric, right, left); gutter support
with two calculation modes; support for bleed and trim; a fullwidth
environment; exported dimensions for margin-aware content.

