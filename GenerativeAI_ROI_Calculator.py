#!/usr/bin/env python3
"""
Generative AI ROI Calculator
Interactive tool to calculate ROI for different generative AI implementations
"""

import pandas as pd
import numpy as np

class GenerativeAI_ROI_Calculator:
    def __init__(self):
        """Initialize ROI calculator with industry benchmarks"""
        self.industry_benchmarks = {
            'Healthcare': {'avg_roi': 25, 'implementation_cost': 400, 'payback_months': 5.3},
            'Financial Services': {'avg_roi': 50, 'implementation_cost': 300, 'payback_months': 4.5},
            'Retail & E-commerce': {'avg_roi': 30, 'implementation_cost': 80, 'payback_months': 3.8},
            'Manufacturing': {'avg_roi': 35, 'implementation_cost': 250, 'payback_months': 5.0},
            'Technology': {'avg_roi': 45, 'implementation_cost': 125, 'payback_months': 5.0},
            'Pharmaceuticals': {'avg_roi': 40, 'implementation_cost': 500, 'payback_months': 5.0}
        }

        self.use_case_benchmarks = {
            'Customer Service Automation': {'roi': 167, 'cost': 150, 'savings': 400},
            'Document Processing': {'roi': 250, 'cost': 100, 'savings': 350},
            'Personalized Recommendations': {'roi': 213, 'cost': 80, 'savings': 250},
            'Fraud Detection': {'roi': 167, 'cost': 300, 'savings': 800},
            'Predictive Maintenance': {'roi': 140, 'cost': 250, 'savings': 600},
            'Content Generation': {'roi': 167, 'cost': 75, 'savings': 200}
        }

    def calculate_basic_roi(self, initial_investment, annual_savings, time_period_years=1):
        """Calculate basic ROI percentage"""
        total_savings = annual_savings * time_period_years
        roi_amount = total_savings - initial_investment
        roi_percentage = (roi_amount / initial_investment) * 100

        return {
            'roi_percentage': roi_percentage,
            'roi_amount': roi_amount,
            'total_savings': total_savings,
            'payback_months': (initial_investment / annual_savings) * 12 if annual_savings > 0 else float('inf')
        }

    def calculate_npv(self, initial_investment, annual_cash_flows, discount_rate=0.10, years=3):
        """Calculate Net Present Value"""
        npv = -initial_investment
        for year in range(1, years + 1):
            npv += annual_cash_flows / ((1 + discount_rate) ** year)
        return npv

    def industry_comparison(self, your_roi, your_industry):
        """Compare your ROI against industry benchmarks"""
        if your_industry not in self.industry_benchmarks:
            return "Industry not found in benchmarks"

        benchmark = self.industry_benchmarks[your_industry]
        comparison = {
            'your_roi': your_roi,
            'industry_avg': benchmark['avg_roi'],
            'performance': 'Above Average' if your_roi > benchmark['avg_roi'] else 'Below Average',
            'difference': your_roi - benchmark['avg_roi']
        }

        return comparison

    def scenario_analysis(self, base_investment, base_savings, scenarios):
        """Run multiple ROI scenarios"""
        results = {}

        for scenario_name, multipliers in scenarios.items():
            investment = base_investment * multipliers.get('investment_multiplier', 1.0)
            savings = base_savings * multipliers.get('savings_multiplier', 1.0)

            roi_calc = self.calculate_basic_roi(investment, savings)
            results[scenario_name] = roi_calc

        return results

    def use_case_benchmark(self, use_case):
        """Get benchmark data for specific use case"""
        if use_case in self.use_case_benchmarks:
            return self.use_case_benchmarks[use_case]
        else:
            return "Use case not found in benchmarks"

    def interactive_calculator(self):
        """Interactive ROI calculation"""
        print("=== GENERATIVE AI ROI CALCULATOR ===\n")

        # Get user inputs
        print("Enter your project details:")
        try:
            investment = float(input("Initial investment ($K): "))
            annual_savings = float(input("Expected annual savings ($K): "))
            industry = input("Industry (Healthcare/Financial Services/Retail & E-commerce/Manufacturing/Technology/Pharmaceuticals): ")

            # Calculate ROI
            roi_result = self.calculate_basic_roi(investment * 1000, annual_savings * 1000)

            print(f"\n=== RESULTS ===")
            print(f"ROI Percentage: {roi_result['roi_percentage']:.1f}%")
            print(f"Payback Period: {roi_result['payback_months']:.1f} months")
            print(f"Annual ROI Amount: ${roi_result['roi_amount']:,.0f}")

            # Industry comparison
            if industry in self.industry_benchmarks:
                comparison = self.industry_comparison(roi_result['roi_percentage'], industry)
                print(f"\n=== INDUSTRY COMPARISON ===")
                print(f"Your ROI: {comparison['your_roi']:.1f}%")
                print(f"Industry Average: {comparison['industry_avg']}%")
                print(f"Performance: {comparison['performance']}")
                print(f"Difference: {comparison['difference']:+.1f} percentage points")

            return roi_result

        except ValueError:
            print("Invalid input. Please enter numeric values.")
            return None

def main():
    """Main execution function"""
    calculator = GenerativeAI_ROI_Calculator()

    # Example calculation
    print("EXAMPLE CALCULATION:")
    example_result = calculator.calculate_basic_roi(150000, 400000)  # $150K investment, $400K annual savings
    print(f"Investment: $150K, Annual Savings: $400K")
    print(f"ROI: {example_result['roi_percentage']:.1f}%")
    print(f"Payback: {example_result['payback_months']:.1f} months\n")

    # Interactive mode
    interactive_result = calculator.interactive_calculator()

    return calculator

if __name__ == "__main__":
    calculator = main()
