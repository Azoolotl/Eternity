# Eternity build repository

This repository builds **Relics of Eternity** for Minecraft Java 1.21.11 / Fabric.

## Add the mod source

Upload the source archive to this exact path:

`source/RelicsOfEternity-0.5.0-source.zip`

After that file is committed to `main`, GitHub Actions automatically runs the build with JDK 21 and Gradle 9.2.

## Download the compiled JAR

Open **Actions → Build Relics of Eternity → latest successful run → Artifacts** and download `Relics-of-Eternity-0.5.0`.

The workflow only runs on changes to the source archive or its own workflow file.
