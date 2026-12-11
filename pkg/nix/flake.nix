# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
{
  description = "pain001-fast: native Rust validation extension for pain001";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAllSystems = nixpkgs.lib.genAttrs systems;
    in {
      packages = forAllSystems (system:
        let
          pkgs = import nixpkgs { inherit system; };
        in {
          default = pkgs.python312Packages.buildPythonPackage {
            pname = "pain001-fast";
            version = "0.0.98";
            pyproject = true;
            src = ./../..;
            cargoDeps = pkgs.rustPlatform.importCargoLock {
              lockFile = ./../../Cargo.lock;
            };
            nativeBuildInputs = with pkgs.rustPlatform; [
              cargoSetupHook
              maturinBuildHook
            ];
          };
        });
    };
}
