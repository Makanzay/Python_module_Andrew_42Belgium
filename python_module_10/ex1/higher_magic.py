from typing import Callable


def spell_combiner(
    spell1: Callable[[str, int], str],
    spell2: Callable[[str, int], str],
) -> Callable[[str, int], tuple[str, str]]:
    if not callable(spell1) or not callable(spell2):
        raise TypeError("spell_combiner expects callable spells")

    def combined_spell(target: str, power: int) -> tuple[str, str]:
        return spell1(target, power), spell2(target, power)

    return combined_spell


def power_amplifier(
    base_spell: Callable[[str, int], str],
    multiplier: int,
) -> Callable[[str, int], str]:
    if not callable(base_spell):
        raise TypeError("power_amplifier expects a callable spell")

    def amplified_spell(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified_spell


def conditional_caster(
    condition: Callable[[str, int], bool],
    spell: Callable[[str, int], str],
) -> Callable[[str, int], str]:
    if not callable(condition) or not callable(spell):
        raise TypeError("conditional_caster expects callable arguments")

    def conditional_spell(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return conditional_spell


def spell_sequence(
    spells: list[Callable[[str, int], str]],
) -> Callable[[str, int], list[str]]:
    if not all(callable(spell) for spell in spells):
        raise TypeError("spell_sequence expects callable spells")

    def sequence_spell(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]

    return sequence_spell


def main() -> None:
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} with {power} power"

    def heal(target: str, power: int) -> str:
        return f"Heals {target} for {power} HP"

    def enough_power(target: str, power: int) -> bool:
        return power >= 10

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(f"Combined spell result: {combined('Dragon', 10)}")
    print("Testing power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print(f"Original: 10, Amplified: {mega_fireball('Dragon', 10)}")
    print("Testing conditional caster...")
    safe_cast = conditional_caster(enough_power, fireball)
    print(safe_cast("Dragon", 5))
    print(safe_cast("Dragon", 15))
    print("Testing spell sequence...")
    sequence = spell_sequence([fireball, heal])
    print(sequence("Dragon", 20))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Unexpected Error: {e}")
    except KeyboardInterrupt:
        print("The user cut off the program")
