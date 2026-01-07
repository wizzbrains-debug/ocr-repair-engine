from ocr_engine import clean_text

result = clean_text(
    "aqua sodlum chlorlde benzoaie limonenc",
    domain="cosmetic"
)

print("ORIGINAL :", result.original_text)
print("CLEANED  :", result.cleaned_text)
print("CONF     :", result.confidence)
print("METADATA :", result.metadata)
