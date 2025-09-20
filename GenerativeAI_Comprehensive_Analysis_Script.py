#!/usr/bin/env python3
"""
Generative AI Adoption and ROI Analysis Script
Comprehensive analysis of generative AI adoption across industries with ROI calculations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

class GenerativeAIAnalyzer:
    def __init__(self, data_directory="."):
        """Initialize the analyzer with data directory path"""
        self.data_dir = Path(data_directory)
        self.datasets = {}
        self.load_datasets()

    def load_datasets(self):
        """Load all generative AI datasets"""
        files = {
            'industry': 'GenerativeAI_Industry_Adoption_ROI_Analysis_2024.csv',
            'segments': 'GenerativeAI_Market_Penetration_by_Enterprise_Segment.csv',
            'cases': 'GenerativeAI_Real_World_ROI_Case_Studies.csv',
            'use_cases': 'GenerativeAI_Use_Case_ROI_Analysis_Detailed.csv',
            'barriers': 'GenerativeAI_Implementation_Barriers_Analysis.csv',
            'costs': 'GenerativeAI_Cost_Structure_Investment_Framework.csv'
        }

        for key, filename in files.items():
            try:
                self.datasets[key] = pd.read_csv(self.data_dir / filename)
                print(f"✓ Loaded {filename}")
            except FileNotFoundError:
                print(f"✗ File not found: {filename}")

    def industry_analysis(self):
        """Analyze industry adoption patterns and ROI"""
        df = self.datasets['industry']

        print("\n=== INDUSTRY ADOPTION ANALYSIS ===")
        print(f"Average adoption rate: {df['Adoption_Rate_2024'].mean():.1f}%")
        print(f"Average production deployment: {df['Production_Deployment'].mean():.1f}%")
        print(f"Average ROI: {df['Avg_ROI_Percentage'].mean():.1f}%")

        # Top performers
        print("\nTop 3 Industries by Adoption Rate:")
        top_adoption = df.nlargest(3, 'Adoption_Rate_2024')[['Industry', 'Adoption_Rate_2024']]
        for _, row in top_adoption.iterrows():
            print(f"  {row['Industry']}: {row['Adoption_Rate_2024']}%")

        print("\nTop 3 Industries by ROI:")
        top_roi = df.nlargest(3, 'Avg_ROI_Percentage')[['Industry', 'Avg_ROI_Percentage']]
        for _, row in top_roi.iterrows():
            print(f"  {row['Industry']}: {row['Avg_ROI_Percentage']}%")

        return df

    def segment_analysis(self):
        """Analyze market penetration by enterprise segment"""
        df = self.datasets['segments']

        print("\n=== MARKET SEGMENT ANALYSIS ===")

        # Investment analysis
        total_investment = df['Avg_Investment_Millions'].sum()
        print(f"Total average investment across segments: ${total_investment}M")

        # ROI efficiency (adoption rate / investment ratio)
        df['ROI_Efficiency'] = df['Adoption_Rate'] / df['Avg_Investment_Millions']

        print("\nMost Investment Efficient Segments:")
        efficient = df.nlargest(3, 'ROI_Efficiency')[['Segment', 'ROI_Efficiency']]
        for _, row in efficient.iterrows():
            print(f"  {row['Segment']}: {row['ROI_Efficiency']:.2f} adoption points per $M")

        return df

    def roi_case_analysis(self):
        """Analyze real-world ROI case studies"""
        df = self.datasets['cases']

        print("\n=== ROI CASE STUDY ANALYSIS ===")

        # Industry distribution
        industry_counts = df['Industry'].value_counts()
        print("\nCase Studies by Industry:")
        for industry, count in industry_counts.items():
            print(f"  {industry}: {count} cases")

        # High-impact cases
        print("\nHighest Impact Cases (by quantified benefit):")
        high_impact = df.nlargest(3, 'Quantified_Benefit')[['Company', 'Use_Case', 'Quantified_Benefit']]
        for _, row in high_impact.iterrows():
            print(f"  {row['Company']}: {row['Use_Case']} - {row['Quantified_Benefit']:,}")

        return df

    def barrier_analysis(self):
        """Analyze implementation barriers and their impact"""
        df = self.datasets['barriers']

        print("\n=== IMPLEMENTATION BARRIER ANALYSIS ===")

        # Top barriers
        print("Top 5 Implementation Barriers:")
        top_barriers = df.nlargest(5, 'Percentage_Citing_as_Major_Barrier')
        for _, row in top_barriers.iterrows():
            print(f"  {row['Barrier']}: {row['Percentage_Citing_as_Major_Barrier']}% cite as major barrier")

        # Cost analysis
        total_barrier_cost = df['Cost_to_Address_K'].sum()
        print(f"\nTotal cost to address all barriers: ${total_barrier_cost}K")

        # Time analysis
        avg_resolution_time = df['Time_to_Resolve_Months'].mean()
        print(f"Average time to resolve barriers: {avg_resolution_time:.1f} months")

        return df

    def cost_analysis(self):
        """Analyze cost structure and investment framework"""
        df = self.datasets['costs']

        print("\n=== COST STRUCTURE ANALYSIS ===")

        # Budget allocation
        print("Budget Allocation by Category:")
        budget_sorted = df.sort_values('Percentage_of_Total_Budget', ascending=False)
        for _, row in budget_sorted.iterrows():
            print(f"  {row['Cost_Category']}: {row['Percentage_of_Total_Budget']}%")

        # Enterprise size comparison
        small_total = df['Small_Enterprise_K'].sum()
        mid_total = df['Mid_Market_K'].sum()
        large_total = df['Large_Enterprise_K'].sum()

        print(f"\nTotal Investment by Enterprise Size:")
        print(f"  Small Enterprise: ${small_total}K")
        print(f"  Mid-Market: ${mid_total}K") 
        print(f"  Large Enterprise: ${large_total}K")

        return df

    def generate_insights(self):
        """Generate strategic insights from all datasets"""
        print("\n" + "="*60)
        print("STRATEGIC INSIGHTS AND RECOMMENDATIONS")
        print("="*60)

        industry_df = self.datasets['industry']
        segments_df = self.datasets['segments']

        # Key findings
        best_roi_industry = industry_df.loc[industry_df['Avg_ROI_Percentage'].idxmax(), 'Industry']
        best_roi_value = industry_df['Avg_ROI_Percentage'].max()

        highest_adoption = industry_df.loc[industry_df['Adoption_Rate_2024'].idxmax(), 'Industry']
        highest_adoption_rate = industry_df['Adoption_Rate_2024'].max()

        print(f"1. BEST ROI INDUSTRY: {best_roi_industry} ({best_roi_value}% ROI)")
        print(f"2. HIGHEST ADOPTION: {highest_adoption} ({highest_adoption_rate}% adoption)")

        # Market opportunity
        market_size_total = industry_df['Market_Size_2024_Billions'].sum()
        print(f"3. TOTAL MARKET SIZE: ${market_size_total:.1f}B across all industries")

        # Segment insights
        best_segment = segments_df.loc[segments_df['Adoption_Rate'].idxmax(), 'Segment']
        best_segment_rate = segments_df['Adoption_Rate'].max()
        print(f"4. LEADING SEGMENT: {best_segment} ({best_segment_rate}% adoption)")

        return {
            'best_roi_industry': best_roi_industry,
            'best_roi_value': best_roi_value,
            'highest_adoption': highest_adoption,
            'market_size_total': market_size_total
        }

    def run_full_analysis(self):
        """Run complete analysis pipeline"""
        print("GENERATIVE AI ADOPTION AND ROI ANALYSIS")
        print("="*50)

        self.industry_analysis()
        self.segment_analysis() 
        self.roi_case_analysis()
        self.barrier_analysis()
        self.cost_analysis()
        insights = self.generate_insights()

        return insights

def main():
    """Main execution function"""
    analyzer = GenerativeAIAnalyzer()
    insights = analyzer.run_full_analysis()

    print("\n✅ Analysis complete! Key insights saved to insights dictionary.")
    return analyzer, insights

if __name__ == "__main__":
    analyzer, insights = main()
