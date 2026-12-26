import os

TEXT = """Dark Coffee Vanilla, inspired-by (50g batch, ~20% parfum)
Weigh into a clean amber bottle: 2.2g black coffee CO2 extract, 2.0g vanilla absolute, 0.9g patchouli essential oil, 0.8g cedarwood essential oil, 1.2g jasmine absolute, 0.8g orange blossom absolute, 0.7g pear fragrance oil, 0.4g pink pepper essential oil, 1.0g dipropylene glycol. Stir 2 minutes until the absolutes loosen; coffee outweighs vanilla on purpose, so bitterness leads and the blend stays deep and dark, never a sweet cafe drink. Add 40g perfumer's alcohol (96% ethanol) slowly, cap, and roll gently, never shake hard. Macerate dark and cool 14 days, rolling once daily for the first 7 days, then cure 7 more days untouched. Chill 2 hours, paper-filter if hazy, bottle, and rest 48 hours before wearing.
Safety: patch-test 1 spray on inner elbow and wait 24 hours; stop if redness or itching appears. Keep from eyes, broken skin, children and flame; check each supplier's IFRA skin limit before scaling."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
