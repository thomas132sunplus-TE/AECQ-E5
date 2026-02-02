
import pandas as pd
import glob
pd.set_option('display.max_columns', 30)
pd.set_option('display.width', 200)
pd.set_option('display.max_colwidth', 30)

# Use glob to find all CSV files in the current directory
csv_files = [file for file in glob.glob('QFH649*_25C.csv') if not file.startswith('AECQ_E5_')]
print ("**** file list***",csv_files)
print ("\n\n")
print ("==================================== filtering is start  ==================================\n\n")


# Process each CSV file
for input_file_name in csv_files:
    print(f'Processing file: {input_file_name}')
    
    # Read the CSV file into a DataFrame
    df = pd.read_csv(input_file_name)
    print("original stdf shape:", df.shape)   
    
    # Define the columns to include in the output CSV
    columns_to_include = ['PartId','HBIN','4310.89641:OS_USB','4320.69131:OS_LVDS0_N','5560.52563:VDAC_DNL','5220.101316:Q649_SAR0_DNL','5250.33062:SAR1_ADC_SNR',
                          '5310.109660:Q649_CVBS_DNL','5100.66868:ADAC_0R_SNR','5120.25742:ADAC_0L_SNR','5000.101956:AADC_AINR0_SNDR',
                          '5930.63105:USB_DP0_DC00_K','5940.50782:USB_DM0_DC00_K','5720.49569:USB_DP0_dc01_J','5780.37247:USB_DM0_dc01_K',
                          '2500.60497:PWRLeak_v3p3','2501.96436:PWRLek_v1p1','2502.107276:PWRLeak_vddq']
  
    # Create a new DataFrame with only the selected columns
    df_filtered = df[columns_to_include].copy() 
    #df_filtered = df[columns_to_include]
    df_filtered = df_filtered.drop([0,3])
    
    # Remove rows where 'HBIN' value is greater than 1
    #df_filtered = df_filtered[(df_filtered['HBIN'] == 1) | (df_filtered.index.isin(range(0, 4))) ]
    df_filtered = df_filtered[df_filtered.index.isin(range(0, 40)) ]
    
    print("df_filtered shape:", df_filtered.shape)
    print(df_filtered)
      
    # Save the filtered DataFrame to a new CSV file
    output_file_name = 'AECQ_E5_' + input_file_name
    df_filtered.to_csv(output_file_name, index=False)
    


    # ===================== PAT limit 計算區塊 (filter.py 沒有) =====================
    pat_limits = []
    for col in columns_to_include:
        if col in ['PartId', 'HBIN']:
            continue
        # 先將欄位轉為數值，非數值自動變成 NaN
        numeric_col = pd.to_numeric(df_filtered[col], errors='coerce')
        mean = numeric_col.mean()
        std = numeric_col.std()
        pat_lower = mean - 6 * std
        pat_upper = mean + 6 * std
        pat_limits.append({
            'Parameter': col,
            'Mean': mean,
            'Std': std,
            'PAT_Lower': pat_lower,
            'PAT_Upper': pat_upper
        })
    pat_limits_df = pd.DataFrame(pat_limits)
    pat_limit_file = 'PAT_limit_' + input_file_name
    pat_limits_df.to_csv(pat_limit_file, index=False)
    print(f'PAT limits saved to: {pat_limit_file}')
    # ===================== PAT limit 計算區塊 (filter.py 沒有) =====================

    print(f'Processing completed for file: {input_file_name}')
    print("===========================================================\n")
