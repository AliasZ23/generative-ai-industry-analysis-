# Create Python analysis scripts for the generative AI datasets
import pandas as pd

print("=== CREATING PYTHON ANALYSIS SCRIPTS ===\n")

# 1. Main Analysis Script
main_analysis_script = '''#!/usr/bin/env python3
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
        
        print("\\n=== INDUSTRY ADOPTION ANALYSIS ===")
        print(f"Average adoption rate: {df['Adoption_Rate_2024'].mean():.1f}%")
        print(f"Average production deployment: {df['Production_Deployment'].mean():.1f}%")
        print(f"Average ROI: {df['Avg_ROI_Percentage'].mean():.1f}%")
        
        # Top performers
        print("\\nTop 3 Industries by Adoption Rate:")
        top_adoption = df.nlargest(3, 'Adoption_Rate_2024')[['Industry', 'Adoption_Rate_2024']]
        for _, row in top_adoption.iterrows():
            print(f"  {row['Industry']}: {row['Adoption_Rate_2024']}%")
        
        print("\\nTop 3 Industries by ROI:")
        top_roi = df.nlargest(3, 'Avg_ROI_Percentage')[['Industry', 'Avg_ROI_Percentage']]
        for _, row in top_roi.iterrows():
            print(f"  {row['Industry']}: {row['Avg_ROI_Percentage']}%")
        
        return df
    
    def segment_analysis(self):
        """Analyze market penetration by enterprise segment"""
        df = self.datasets['segments']
        
        print("\\n=== MARKET SEGMENT ANALYSIS ===")
        
        # Investment analysis
        total_investment = df['Avg_Investment_Millions'].sum()
        print(f"Total average investment across segments: ${total_investment}M")
        
        # ROI efficiency (adoption rate / investment ratio)
        df['ROI_Efficiency'] = df['Adoption_Rate'] / df['Avg_Investment_Millions']
        
        print("\\nMost Investment Efficient Segments:")
        efficient = df.nlargest(3, 'ROI_Efficiency')[['Segment', 'ROI_Efficiency']]
        for _, row in efficient.iterrows():
            print(f"  {row['Segment']}: {row['ROI_Efficiency']:.2f} adoption points per $M")
        
        return df
    
    def roi_case_analysis(self):
        """Analyze real-world ROI case studies"""
        df = self.datasets['cases']
        
        print("\\n=== ROI CASE STUDY ANALYSIS ===")
        
        # Industry distribution
        industry_counts = df['Industry'].value_counts()
        print("\\nCase Studies by Industry:")
        for industry, count in industry_counts.items():
            print(f"  {industry}: {count} cases")
        
        # High-impact cases
        print("\\nHighest Impact Cases (by quantified benefit):")
        high_impact = df.nlargest(3, 'Quantified_Benefit')[['Company', 'Use_Case', 'Quantified_Benefit']]
        for _, row in high_impact.iterrows():
            print(f"  {row['Company']}: {row['Use_Case']} - {row['Quantified_Benefit']:,}")
        
        return df
    
    def barrier_analysis(self):
        """Analyze implementation barriers and their impact"""
        df = self.datasets['barriers']
        
        print("\\n=== IMPLEMENTATION BARRIER ANALYSIS ===")
        
        # Top barriers
        print("Top 5 Implementation Barriers:")
        top_barriers = df.nlargest(5, 'Percentage_Citing_as_Major_Barrier')
        for _, row in top_barriers.iterrows():
            print(f"  {row['Barrier']}: {row['Percentage_Citing_as_Major_Barrier']}% cite as major barrier")
        
        # Cost analysis
        total_barrier_cost = df['Cost_to_Address_K'].sum()
        print(f"\\nTotal cost to address all barriers: ${total_barrier_cost}K")
        
        # Time analysis
        avg_resolution_time = df['Time_to_Resolve_Months'].mean()
        print(f"Average time to resolve barriers: {avg_resolution_time:.1f} months")
        
        return df
    
    def cost_analysis(self):
        """Analyze cost structure and investment framework"""
        df = self.datasets['costs']
        
        print("\\n=== COST STRUCTURE ANALYSIS ===")
        
        # Budget allocation
        print("Budget Allocation by Category:")
        budget_sorted = df.sort_values('Percentage_of_Total_Budget', ascending=False)
        for _, row in budget_sorted.iterrows():
            print(f"  {row['Cost_Category']}: {row['Percentage_of_Total_Budget']}%")
        
        # Enterprise size comparison
        small_total = df['Small_Enterprise_K'].sum()
        mid_total = df['Mid_Market_K'].sum()
        large_total = df['Large_Enterprise_K'].sum()
        
        print(f"\\nTotal Investment by Enterprise Size:")
        print(f"  Small Enterprise: ${small_total}K")
        print(f"  Mid-Market: ${mid_total}K") 
        print(f"  Large Enterprise: ${large_total}K")
        
        return df
    
    def generate_insights(self):
        """Generate strategic insights from all datasets"""
        print("\\n" + "="*60)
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
    
    print("\\n✅ Analysis complete! Key insights saved to insights dictionary.")
    return analyzer, insights

if __name__ == "__main__":
    analyzer, insights = main()
'''

with open('GenerativeAI_Comprehensive_Analysis_Script.py', 'w') as f:
    f.write(main_analysis_script)

print("✓ Created: GenerativeAI_Comprehensive_Analysis_Script.py")
print("  Complete analysis pipeline for all datasets")
print()

# 2. ROI Calculator Script
roi_calculator_script = '''#!/usr/bin/env python3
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
        print("=== GENERATIVE AI ROI CALCULATOR ===\\n")
        
        # Get user inputs
        print("Enter your project details:")
        try:
            investment = float(input("Initial investment ($K): "))
            annual_savings = float(input("Expected annual savings ($K): "))
            industry = input("Industry (Healthcare/Financial Services/Retail & E-commerce/Manufacturing/Technology/Pharmaceuticals): ")
            
            # Calculate ROI
            roi_result = self.calculate_basic_roi(investment * 1000, annual_savings * 1000)
            
            print(f"\\n=== RESULTS ===")
            print(f"ROI Percentage: {roi_result['roi_percentage']:.1f}%")
            print(f"Payback Period: {roi_result['payback_months']:.1f} months")
            print(f"Annual ROI Amount: ${roi_result['roi_amount']:,.0f}")
            
            # Industry comparison
            if industry in self.industry_benchmarks:
                comparison = self.industry_comparison(roi_result['roi_percentage'], industry)
                print(f"\\n=== INDUSTRY COMPARISON ===")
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
    print(f"Payback: {example_result['payback_months']:.1f} months\\n")
    
    # Interactive mode
    interactive_result = calculator.interactive_calculator()
    
    return calculator

if __name__ == "__main__":
    calculator = main()
'''

with open('GenerativeAI_ROI_Calculator.py', 'w') as f:
    f.write(roi_calculator_script)

print("✓ Created: GenerativeAI_ROI_Calculator.py")
print("  Interactive ROI calculator with industry benchmarks")
print()

# 3. Data Visualization Script
visualization_script = '''#!/usr/bin/env python3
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
        
        print("\\n✅ All visualizations saved as PNG files:")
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
'''

with open('GenerativeAI_Data_Visualizer.py', 'w') as f:
    f.write(visualization_script)

print("✓ Created: GenerativeAI_Data_Visualizer.py")
print("  Comprehensive data visualization and dashboard generator")
print()

print("="*70)
print("🐍 PYTHON ANALYSIS SCRIPTS CREATED:")
print("="*70)

scripts = [
    ("GenerativeAI_Comprehensive_Analysis_Script.py", "Complete analysis pipeline with insights generation"),
    ("GenerativeAI_ROI_Calculator.py", "Interactive ROI calculator with industry benchmarks"),
    ("GenerativeAI_Data_Visualizer.py", "Comprehensive visualization and dashboard generator")
]

for script, description in scripts:
    print(f"📜 {script}")
    print(f"   {description}")
    print()

print("USAGE INSTRUCTIONS:")
print("1. Download all CSV files and Python scripts to the same directory")
print("2. Install required packages: pip install pandas numpy matplotlib seaborn")
print("3. Run scripts individually or import as modules")
print("4. The comprehensive script provides a complete analysis pipeline")
print("5. The ROI calculator allows interactive calculations")
print("6. The visualizer creates professional charts and dashboards")