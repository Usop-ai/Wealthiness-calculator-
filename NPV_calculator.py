equity = float(input("Please input your equity: "))
debt = float(input("Please input your debt: "))
cost_of_equity = float(input("Please input the cost of equity (%): ")) / 100
cost_of_debt = float(input("Please input the cost of debt (%): ")) / 100
tax = float(input("Please input your tax rate (%): ")) / 100

total = equity + debt
equity_weight = equity / total
debt_weight = debt / total

wacc = equity_weight * cost_of_equity + debt_weight * cost_of_debt * (1 - tax)
print(f"WACC: {wacc:.4f} ({wacc*100:.2f}%)")

investment = float(input("Please input your required investment: "))
cash_flows = [float(cf.strip()) for cf in input("Please enter the cash flows, separated by commas: ").split(",")]

discount_rate = wacc

npv = -investment   
for t, cf in enumerate(cash_flows, start=1):
    npv += cf / ((1 + discount_rate) ** t)

print(f"NPV: ${npv:.2f}")

if npv > 0:
    print("Since NPV is positive, the project is financially acceptable.")
elif npv < 0:
    print("Since NPV is negative, the project should be rejected.")
else:
    print("NPV is zero, so the project breaks even.")

print("Let's look at NPV with discount rate = 0")
npv_zero = -investment + sum(cash_flows)
print(f"NPV at 0%: ${npv_zero:.2f}")

def calculate_npv(rate, investment, cashflows):
    total = -investment
    for t, cf in enumerate(cashflows, start=1):
        total += cf / ((1 + rate) ** t)
    return total


def calculate_irr_step(investment, cashflows, start=-0.99, end=1.0, step=0.0001):
    rate = start
    previous_npv = calculate_npv(rate, investment, cashflows)

    while rate <= end:
        rate += step
        current_npv = calculate_npv(rate, investment, cashflows)

        if abs(previous_npv) < 1e-10:
            return rate - step

        if previous_npv * current_npv < 0:
            return rate

        previous_npv = current_npv

    return None

irr = calculate_irr_step(investment, cash_flows)

if irr is not None:
    print(f"IRR: {irr:.4f}")
    print(f"IRR %: {irr * 100:.2f}%")

    if irr > wacc:
        print("Since IRR is greater than WACC, the project is acceptable.")
    elif irr < wacc:
        print("Since IRR is less than WACC, the project should be rejected.")
    else:
        print("IRR equals WACC, so the project is at the break-even point.")
else:
    print("IRR could not be found in the chosen range.")