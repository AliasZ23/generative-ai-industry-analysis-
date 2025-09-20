#!/usr/bin/env python3
"""
Generative AI Data Visualization Script
Create comprehensive charts and visualizations for generative AI analysis
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path

class GenerativeAI_Visualizer:
    def __init__(self, data_directory="."):
        """Initialize visualizer with data directory"""
        self.data_dir = Path(data_directory)
        self.datasets = {}
        self.load_datasets()

        # Set style
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")

    def load_datasets(self):
        """Load all datasets"""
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

    def plot_industry_comparison(self):
        """Create industry comparison chart"""
        df = self.datasets['industry']

        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Generative AI Industry Analysis Dashboard', fontsize=16, fontweight='bold')

        # Adoption vs Production
        axes[0,0].scatter(df['Adoption_Rate_2024'], df['Production_Deployment'], 
                         s=df['Avg_ROI_Percentage']*3, alpha=0.7)
        axes[0,0].set_xlabel('Adoption Rate 2024 (%)')
        axes[0,0].set_ylabel('Production Deployment (%)')
        axes[0,0].set_title('Adoption vs Production (bubble size = ROI)')

        # Industry ROI comparison
        df_sorted = df.sort_values('Avg_ROI_Percentage')
        axes[0,1].barh(df_sorted['Industry'], df_sorted['Avg_ROI_Percentage'])
        axes[0,1].set_xlabel('Average ROI (%)')
        axes[0,1].set_title('ROI by Industry')

        # Market size
        axes[1,0].pie(df['Market_Size_2024_Billions'], labels=df['Industry'], autopct='%1.1f%%')
        axes[1,0].set_title('Market Size Distribution ($B)')

        # Growth projections
        axes[1,1].bar(df['Industry'], df['Projected_CAGR'])
        axes[1,1].set_xlabel('Industry')
        axes[1,1].set_ylabel('Projected CAGR (%)')
        axes[1,1].set_title('Growth Projections')
        axes[1,1].tick_params(axis='x', rotation=45)

        plt.tight_layout()
        plt.savefig('industry_analysis_dashboard.png', dpi=300, bbox_inches='tight')
        plt.show()

    def plot_roi_analysis(self):
        """Create ROI analysis visualizations"""
        df = self.datasets['use_cases']

        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Generative AI ROI Analysis', fontsize=16, fontweight='bold')

        # ROI vs Adoption scatter
        colors = {'Financial Services': 'blue', 'Healthcare': 'red', 'Retail & E-commerce': 'green',
                 'Manufacturing': 'orange', 'Technology': 'purple', 'Pharmaceuticals': 'brown',
                 'Retail & Media': 'pink', 'Professional Services': 'gray', 'Retail & Manufacturing': 'olive'}

        for industry in df['Primary_Industry'].unique():
            industry_data = df[df['Primary_Industry'] == industry]
            axes[0,0].scatter(industry_data['ROI_Percentage'], industry_data['Adoption_Rate_Percentage'],
                            c=colors.get(industry, 'black'), label=industry, alpha=0.7, s=100)

        axes[0,0].set_xlabel('ROI Percentage')
        axes[0,0].set_ylabel('Adoption Rate (%)')
        axes[0,0].set_title('ROI vs Adoption Rate by Industry')
        axes[0,0].legend(bbox_to_anchor=(1.05, 1), loc='upper left')

        # Payback period analysis
        df_sorted = df.sort_values('Payback_Period_Months')
        axes[0,1].barh(df_sorted['Use_Case'], df_sorted['Payback_Period_Months'])
        axes[0,1].set_xlabel('Payback Period (Months)')
        axes[0,1].set_title('Payback Period by Use Case')

        # Cost vs Savings
        axes[1,0].scatter(df['Avg_Implementation_Cost_K'], df['Annual_Savings_K'],
                         s=df['ROI_Percentage'], alpha=0.6)
        axes[1,0].set_xlabel('Implementation Cost ($K)')
        axes[1,0].set_ylabel('Annual Savings ($K)')
        axes[1,0].set_title('Cost vs Savings (bubble size = ROI)')

        # Success rates
        axes[1,1].bar(range(len(df)), df['Success_Rate_Percentage'])
        axes[1,1].set_xlabel('Use Case Index')
        axes[1,1].set_ylabel('Success Rate (%)')
        axes[1,1].set_title('Implementation Success Rates')

        plt.tight_layout()
        plt.savefig('roi_analysis_dashboard.png', dpi=300, bbox_inches='tight')
        plt.show()

    def plot_barriers_analysis(self):
        """Create barriers analysis visualization"""
        df = self.datasets['barriers']

        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Implementation Barriers Analysis', fontsize=16, fontweight='bold')

        # Top barriers
        top_barriers = df.nlargest(8, 'Percentage_Citing_as_Major_Barrier')
        axes[0,0].barh(top_barriers['Barrier'], top_barriers['Percentage_Citing_as_Major_Barrier'])
        axes[0,0].set_xlabel('Percentage Citing as Major Barrier')
        axes[0,0].set_title('Top Implementation Barriers')

        # Cost to address barriers
        axes[0,1].scatter(df['Time_to_Resolve_Months'], df['Cost_to_Address_K'],
                         s=df['Percentage_Citing_as_Major_Barrier']*3, alpha=0.7)
        axes[0,1].set_xlabel('Time to Resolve (Months)')
        axes[0,1].set_ylabel('Cost to Address ($K)')
        axes[0,1].set_title('Resolution Time vs Cost')

        # Impact on ROI
        axes[1,0].bar(range(len(df)), df['Impact_on_ROI_Negative'])
        axes[1,0].set_xlabel('Barrier Index')
        axes[1,0].set_ylabel('Negative Impact on ROI (%)')
        axes[1,0].set_title('ROI Impact by Barrier')

        # Barrier frequency vs impact
        axes[1,1].scatter(df['Percentage_Citing_as_Major_Barrier'], df['Impact_on_ROI_Negative'])
        axes[1,1].set_xlabel('Frequency (%)')
        axes[1,1].set_ylabel('ROI Impact (%)')
        axes[1,1].set_title('Barrier Frequency vs Impact')

        plt.tight_layout()
        plt.savefig('barriers_analysis_dashboard.png', dpi=300, bbox_inches='tight')
        plt.show()

    def plot_market_segments(self):
        """Create market segmentation visualization"""
        df = self.datasets['segments']

        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Market Segmentation Analysis', fontsize=16, fontweight='bold')

        # Adoption vs Production bubble chart
        axes[0,0].scatter(df['Adoption_Rate'], df['Production_Rate'],
                         s=df['Avg_Investment_Millions']*2, alpha=0.7)
        axes[0,0].set_xlabel('Adoption Rate (%)')
        axes[0,0].set_ylabel('Production Rate (%)')
        axes[0,0].set_title('Adoption vs Production (bubble = investment)')

        # Investment levels
        df_sorted = df.sort_values('Avg_Investment_Millions')
        axes[0,1].barh(df_sorted['Segment'], df_sorted['Avg_Investment_Millions'])
        axes[0,1].set_xlabel('Average Investment ($M)')
        axes[0,1].set_title('Investment by Segment')

        # Efficiency analysis
        df['Efficiency'] = df['Adoption_Rate'] / df['Avg_Investment_Millions']
        axes[1,0].bar(range(len(df)), df['Efficiency'])
        axes[1,0].set_xlabel('Segment Index')
        axes[1,0].set_ylabel('Adoption per $M Investment')
        axes[1,0].set_title('Investment Efficiency')

        # Segment comparison
        width = 0.35
        x = np.arange(len(df))
        axes[1,1].bar(x - width/2, df['Adoption_Rate'], width, label='Adoption Rate', alpha=0.8)
        axes[1,1].bar(x + width/2, df['Production_Rate'], width, label='Production Rate', alpha=0.8)
        axes[1,1].set_xlabel('Segment')
        axes[1,1].set_ylabel('Rate (%)')
        axes[1,1].set_title('Adoption vs Production Rates')
        axes[1,1].legend()
        axes[1,1].tick_params(axis='x', rotation=45)

        plt.tight_layout()
        plt.savefig('market_segments_dashboard.png', dpi=300, bbox_inches='tight')
        plt.show()

    def create_executive_summary(self):
        """Create executive summary visualization"""
        fig, axes = plt.subplots(2, 3, figsize=(20, 12))
        fig.suptitle('Generative AI Executive Summary Dashboard', fontsize=18, fontweight='bold')

        # Key metrics
        industry_df = self.datasets['industry']
        segments_df = self.datasets['segments']

        # Market size pie chart
        axes[0,0].pie(industry_df['Market_Size_2024_Billions'], labels=industry_df['Industry'], 
                     autopct='%1.1f%%', startangle=90)
        axes[0,0].set_title('Market Size Distribution')

        # ROI leaders
        top_roi = industry_df.nlargest(5, 'Avg_ROI_Percentage')
        axes[0,1].bar(top_roi['Industry'], top_roi['Avg_ROI_Percentage'])
        axes[0,1].set_title('Top 5 Industries by ROI')
        axes[0,1].tick_params(axis='x', rotation=45)

        # Adoption leaders
        top_adoption = industry_df.nlargest(5, 'Adoption_Rate_2024')
        axes[0,2].bar(top_adoption['Industry'], top_adoption['Adoption_Rate_2024'])
        axes[0,2].set_title('Top 5 Industries by Adoption')
        axes[0,2].tick_params(axis='x', rotation=45)

        # Investment by segment
        axes[1,0].bar(segments_df['Segment'], segments_df['Avg_Investment_Millions'])
        axes[1,0].set_title('Investment by Enterprise Segment')
        axes[1,0].tick_params(axis='x', rotation=45)

        # Growth projections
        axes[1,1].bar(industry_df['Industry'], industry_df['Projected_CAGR'])
        axes[1,1].set_title('Projected Growth Rates (CAGR)')
        axes[1,1].tick_params(axis='x', rotation=45)

        # Production readiness
        axes[1,2].scatter(industry_df['Adoption_Rate_2024'], industry_df['Production_Deployment'],
                         s=industry_df['Market_Size_2024_Billions']*5, alpha=0.7)
        axes[1,2].set_xlabel('Adoption Rate (%)')
        axes[1,2].set_ylabel('Production Deployment (%)')
        axes[1,2].set_title('Readiness Matrix (bubble = market size)')

        plt.tight_layout()
        plt.savefig('executive_summary_dashboard.png', dpi=300, bbox_inches='tight')
        plt.show()

    def generate_all_visualizations(self):
        """Generate all visualization dashboards"""
        print("Generating comprehensive visualization suite...")

        self.plot_industry_comparison()
        self.plot_roi_analysis()
        self.plot_barriers_analysis()
        self.plot_market_segments()
        self.create_executive_summary()

        print("\n✅ All visualizations saved as PNG files:")
        print("  - industry_analysis_dashboard.png")
        print("  - roi_analysis_dashboard.png")
        print("  - barriers_analysis_dashboard.png")
        print("  - market_segments_dashboard.png")
        print("  - executive_summary_dashboard.png")

def main():
    """Main execution function"""
    visualizer = GenerativeAI_Visualizer()
    visualizer.generate_all_visualizations()
    return visualizer

if __name__ == "__main__":
    visualizer = main()
