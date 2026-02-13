import matplotlib.pyplot as plt
import numpy as np

def generate_commission_receipts():
    # --- Hard Data: Giles County 2025 ---
    # Financials in Millions (USD)
    shortfall = 5.265
    dec_highway_burn = 0.873  # From Dec 2025 Financial Report
    gift_act_injection = 4.000 # Projected SB2480 Citadel Model
    
    # --- Chart 1: The Shortfall Solution ---
    categories = ['FY25 Budget Shortfall', 'Proposed Burden\n(28% Tax Hike)', 'The Citadel Solution\n(GIFT Act Dividend)']
    values = [shortfall, shortfall, gift_act_injection]
    
    plt.style.use('dark_background')
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    colors1 = ['#e53935', '#ff9800', '#4caf50'] # Red, Orange, Green
    bars1 = ax1.bar(categories, values, color=colors1, edgecolor='white', linewidth=1.5)
    
    ax1.set_title('Wiping Out the $5.26M Shortfall', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Millions (USD)', fontsize=12)
    ax1.set_ylim(0, 6)
    
    for bar in bars1:
        yval = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, yval + 0.1, f'${yval:.2f}M', 
                 ha='center', va='bottom', fontsize=12, fontweight='bold')

    # --- Chart 2: Highway Operational Runway ---
    runway_categories = ['Dec 2025 Highway Burn', 'Months of Runway Gained\nvia $4M Dividend']
    runway_values = [dec_highway_burn, gift_act_injection]
    
    colors2 = ['#b0bec5', '#4caf50']
    bars2 = ax2.bar(runway_categories, runway_values, color=colors2, edgecolor='white', linewidth=1.5)
    
    ax2.set_title('Highway Operations Offset (No Local Tax Required)', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Millions (USD)', fontsize=12)
    ax2.set_ylim(0, 5)
    
    for bar in bars2:
        yval = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, yval + 0.1, f'${yval:.2f}M', 
                 ha='center', va='bottom', fontsize=12, fontweight='bold')
                 
    # Callout text for the exact runway math
    months_covered = gift_act_injection / dec_highway_burn
    ax2.text(1, 2.0, f'Buys {months_covered:.1f} Months\nof 100% Highway Ops', 
             ha='center', va='center', color='white', fontsize=12, 
             bbox=dict(facecolor='black', alpha=0.8, edgecolor='#4caf50', boxstyle='round,pad=0.5'))

    # --- Formatting & Output ---
    plt.tight_layout()
    plt.savefig('district6_financial_offsets.png', dpi=300)
    print("[SUCCESS] Tactical offset visual generated: district6_financial_offsets.png")
    plt.show()

if __name__ == "__main__":
    generate_commission_receipts()