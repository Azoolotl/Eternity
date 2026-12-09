from pathlib import Path

ROOT = Path("workspace/RelicsOfEternity")

def replace(path: str, old: str, new: str) -> None:
    file = ROOT / path
    text = file.read_text()
    if old not in text:
        if new in text:
            return
        raise SystemExit(f"Expected source pattern not found in {path}: {old!r}")
    file.write_text(text.replace(old, new))

# Minecraft 1.21.11 renamed ResourceLocation to Identifier.
for path in (
    "src/main/java/com/relicsofeternity/registry/ModItems.java",
    "src/main/java/com/relicsofeternity/items/RelicStats.java",
    "src/main/java/com/relicsofeternity/passives/RelicPassiveService.java",
):
    replace(path, "import net.minecraft.resources.ResourceLocation;",
                 "import net.minecraft.resources.Identifier;")
    replace(path, "ResourceLocation", "Identifier")

# The old ServerPlayer#serverLevel() helper is no longer present.
replace("src/main/java/com/relicsofeternity/passives/RelicPassiveService.java",
        "player.serverLevel()", "player.level()")
replace("src/main/java/com/relicsofeternity/passives/RelicPassiveService.java",
        "attacker.serverLevel()", "attacker.level()")

# isDay() maps to the Yarn name; Mojang mappings use isBrightOutside().
replace("src/main/java/com/relicsofeternity/passives/RelicPassiveService.java",
        "player.level().isDay()", "player.level().isBrightOutside()")

# ResourceKey#location() is now ResourceKey#identifier().
replace("src/main/java/com/relicsofeternity/uniqueness/RelicLootService.java",
        "key.location()", "key.identifier()")

# Command permissions are now permission-set based.
commands = "src/main/java/com/relicsofeternity/uniqueness/RelicCommands.java"
replace(commands,
        "import net.minecraft.network.chat.Component;",
        "import net.minecraft.network.chat.Component;\nimport net.minecraft.server.permissions.Permission;\nimport net.minecraft.server.permissions.PermissionLevel;")
replace(commands,
        ".requires(source -> source.hasPermission(2))",
        ".requires(source -> source.permissions().hasPermission(\n                                new Permission.HasCommandLevel(PermissionLevel.MODERATORS)))")

# SavedData is persisted by normal world saves after setDirty(); no direct storage save() exists.
uniqueness = "src/main/java/com/relicsofeternity/uniqueness/RelicUniqueness.java"
replace(uniqueness,
        "            level.getServer().overworld().getDataStorage().save();\n", "")
replace(uniqueness,
        "                level.getServer().overworld().getDataStorage().save();\n", "")
replace(uniqueness,
        "tag.getString(RELIC_ID_KEY, \"\")",
        "tag.getString(RELIC_ID_KEY).orElse(\"\")")

# Pin a concrete published Loom version and label this compatibility build 0.5.1.
build = ROOT / "build.gradle"
build_text = build.read_text().replace(
    "id 'net.fabricmc.fabric-loom-remap' version '1.14'",
    "id 'net.fabricmc.fabric-loom-remap' version '1.14.10'"
)
build.write_text(build_text)

props = ROOT / "gradle.properties"
props.write_text(props.read_text().replace("mod_version=0.5.0", "mod_version=0.5.1"))

print("Applied Minecraft 1.21.11 compatibility patch.")
