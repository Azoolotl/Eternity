# Relics of Eternity build repository

This repository builds **Relics of Eternity** for Minecraft Java 1.21.11 / Fabric.

## Source snapshot

The source snapshot is stored as base64 chunks under `source/`. The workflow reassembles and extracts it, then applies `scripts/patch_minecraft_1_21_11.py` to make the v0.5.1 source compatible with the 1.21.11 Mojang mappings before compiling.

## Build environment

GitHub Actions uses JDK 21 and the runner-provided Gradle installation (Gradle 9.2 or newer).

## Download the compiled JAR

Open **Actions → Build Relics of Eternity → latest successful run → Artifacts** and download `Relics-of-Eternity-0.5.1`.

The build workflow runs when the source snapshot, compatibility patch, or workflow itself changes.
