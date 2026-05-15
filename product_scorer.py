def score_product(margin, roi, reviews, competition, differentiation):
    score = 0

    if margin >= 35:
        score += 25
    elif margin >= 25:
        score += 18
    elif margin >= 15:
        score += 10

    if roi >= 100:
        score += 25
    elif roi >= 70:
        score += 18
    elif roi >= 40:
        score += 10

    if reviews <= 100:
        score += 20
    elif reviews <= 500:
        score += 12
    elif reviews <= 1000:
        score += 6

    if competition == "low":
        score += 15
    elif competition == "medium":
        score += 8

    if differentiation == "high":
        score += 15
    elif differentiation == "medium":
        score += 8

    return score


print("\n--- Product Opportunity Scorer ---")

product_name = input("Product name: ")
margin = float(input("Profit margin %: "))
roi = float(input("ROI %: "))
reviews = int(input("Average competitor reviews: "))
competition = input("Competition level (low/medium/high): ").lower()
differentiation = input("Differentiation potential (low/medium/high): ").lower()

score = score_product(margin, roi, reviews, competition, differentiation)

print("\n--- Results ---")
print(f"Product: {product_name}")
print(f"Opportunity Score: {score}/100")

if score >= 75:
    print("Decision: STRONG OPPORTUNITY")
elif score >= 55:
    print("Decision: POSSIBLE OPPORTUNITY")
else:
    print("Decision: AVOID FOR NOW")
