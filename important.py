ancestors = appium_driver.find_elements(
    AppiumBy.XPATH, "(//Text[@Name='High Pass Filter']/ancestor::Custom)"
)

print(f"Total ancestors: {len(ancestors)}")

# Loop through each ancestor
for idx, ancestor in enumerate(ancestors):
    print(f"\nAncestor[{idx}]: Name={ancestor.get_attribute('Name')}")

    # Find all Text elements inside this ancestor
    texts_in_ancestor = ancestor.find_elements(AppiumBy.XPATH, ".//Text")
    print(f"  Total Texts inside Ancestor[{idx}]: {len(texts_in_ancestor)}")

    # Print each Text element's Name
    for t_idx, text_elem in enumerate(texts_in_ancestor):
        print(f"    Text[{t_idx}] = {text_elem.get_attribute('Name')}")