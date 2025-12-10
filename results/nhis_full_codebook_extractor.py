"""
NHIS Complete Variable Dictionary
Maps all NHIS variable codes to readable descriptions
Ready to use for analysis, plotting, and reporting
"""

import pandas as pd
import json
import pickle

def create_nhis_dictionary():
    """
    Create comprehensive NHIS variable dictionary.
    Returns dict mapping variable codes to descriptions.
    """
    
    nhis_dict = {
        # IDENTIFIERS & WEIGHTS
        'RECTYPE': 'Record type',
        'SRVY_YR': 'Survey year',
        'HHX': 'Household number',
        'WTFA_A': 'Final annual weight',
        'PPSU': 'Pseudo-PSU for variance estimation',
        'PSTRAT': 'Pseudo-stratum for variance estimation',
        'IMPNUM_A': 'Imputation number',
        
        # GEOGRAPHY
        'URBRRL23': 'Urban-rural classification (2023)',
        'REGION': 'Census region',
        
        # INTERVIEW
        'INTV_QRT': 'Interview quarter',
        'INTV_MON': 'Interview month',
        'HHRESPSA_FLG': 'Sample adult is household respondent',
        'PROXYFLAG_A': 'Use of proxy for interview',
        'PROXYREL2_A': 'Proxy relationship to sample adult',
        'HHSTAT_A': 'Person is sample adult indicator',
        'ASTATNEW': 'Interview completion status',
        
        # DEMOGRAPHICS
        'SEX_A': 'Sex',
        'AGEP_A': 'Age (top-coded at 85+)',
        'AGE65': 'Age 65 or older',
        'HISP_A': 'Hispanic ethnicity',
        'HISDETP_A': 'Hispanic origin detail',
        'RACEALLP_A': 'Race groups',
        'HISPALLP_A': 'Race with Hispanic origin',
        'EDUCP_A': 'Education level',
        'MAXEDUCP_A': 'Highest education in family',
        
        # HOUSEHOLD
        'AFNOW': 'Active duty military',
        'PCNT18UPTC': 'Number of adults 18+ in household',
        'PCNTLT18TC': 'Number of children <18 in household',
        'PCNTADLT_A': 'Number of adults in family',
        'PCNTKIDS_A': 'Number of children in family',
        'OVER65FLG_A': 'At least 1 person 65+ in family',
        'MLTFAMFLG_A': 'Multiple families in household',
        'PARSTAT_A': 'Parent status',
        'SAPARENTSC_A': 'Sample adult is parent',
        'PCNTADWFP1_A': 'Adults with full-time employment',
        'PCNTADWKP1_A': 'Adults working',
        
        # MARITAL STATUS
        'MARITAL_A': 'Marital status',
        'MARSTAT_A': 'Marital status (detailed)',
        'LEGMSTAT_A': 'Legal marital status',
        'EVRMARRIED_A': 'Ever married',
        'SPOUSLIV_A': 'Spouse lives in household',
        'SPOUSEP_A': 'Spouse present',
        'ORIENT_A': 'Sexual orientation',
        'SPOUSESEX_A': 'Sex of spouse',
        'PRTNRSEX_A': 'Sex of partner',
        'SPOUSAGETC_A': 'Age of spouse',
        'PRTNRAGETC_A': 'Age of partner',
        'SPOUSEDUCP_A': 'Education of spouse',
        'PRTNREDUCP_A': 'Education of partner',
        'SPOUSWRK_A': 'Spouse working',
        'PRTNRWRK_A': 'Partner working',
        'SPOUSWKFT_A': 'Spouse working full-time',
        'PRTNRWKFT_A': 'Partner working full-time',
        'SASPPRACE_A': 'Race of spouse/partner',
        'SASPPHISP_A': 'Hispanic ethnicity of spouse/partner',
        
        # HEALTH STATUS
        'PHSTAT_A': 'General health status',
        'LSATIS4_A': 'Life satisfaction',
        'HLTHCOND_A': 'Any health condition',
        
        # MENTAL HEALTH - K6 SCALE
        'K6SPD_A': 'K6 psychological distress score',
        'SAD_A': 'How often feel sad',
        'NERVOUS_A': 'How often feel nervous',
        'RESTLESS_A': 'How often feel restless',
        'HOPELESS_A': 'How often feel hopeless',
        'EFFORT_A': 'Everything was an effort',
        'WORTHLESS_A': 'Feel worthless',
        
        # MENTAL HEALTH - ANXIETY & DEPRESSION
        'ANXFREQ_A': 'Frequency of anxiety',
        'ANXMED_A': 'Intensity of anxiety',
        'ANXLEVEL_A': 'Anxiety level last time',
        'ANXEV_A': 'Ever told had anxiety disorder',
        'DEPFREQ_A': 'Frequency of depression',
        'DEPMED_A': 'Intensity of depression',
        'DEPLEVEL_A': 'Depression level last time',
        'DEPEV_A': 'Ever told had depression',
        'MHRX_A': 'Take mental health medication',
        'MHTHRPY_A': 'Received mental health counseling (12 months)',
        'MHTPYNOW_A': 'Currently receiving counseling',
        'MHTHDLY_A': 'Mental health treatment delayed',
        'MHTHND_A': 'Mental health treatment not received',
        'DEMENEV_A': 'Ever told had dementia',
        
        # SOCIAL SUPPORT
        'SUPPORT_A': 'Get social/emotional support needed',
        'LONELY_A': 'Feel lonely',
        'SOCERRNDS_A': 'Difficulty doing errands alone',
        'SOCSCLPAR_A': 'Difficulty in social activities',
        'SOCWRKLIM_A': 'Social activities limited by health',
        'CEVOLUN1_A': 'Volunteer work (12 months)',
        'CEVOLUN2_A': 'Hours per week volunteer',
        'CEVOTELC_A': 'Voted in last election',
        'CEMMETNG_A': 'Attended club meeting',
        
        # CARDIOVASCULAR
        'HYPEV_A': 'Ever told had hypertension',
        'HYPDIF_A': 'Hypertension on 2+ visits',
        'HYP12M_A': 'Hypertension (12 months)',
        'HYPMED_A': 'Taking blood pressure medication',
        'CHLEV_A': 'Ever had high cholesterol',
        'CHL12M_A': 'High cholesterol (12 months)',
        'CHLMED_A': 'Taking cholesterol medication',
        'CHDEV_A': 'Ever had coronary heart disease',
        'ANGEV_A': 'Ever had angina',
        'MIEV_A': 'Ever had heart attack',
        'STREV_A': 'Ever had stroke',
        
        # RESPIRATORY
        'ASEV_A': 'Ever had asthma',
        'ASTILL_A': 'Still have asthma',
        'ASAT12M_A': 'Asthma episode (12 months)',
        'ASER12M_A': 'Asthma ER visit (12 months)',
        'COPDEV_A': 'Ever told had COPD',
        
        # DIABETES
        'DIBEV_A': 'Ever told had diabetes',
        'PREDIB_A': 'Ever told had prediabetes',
        'GESDIB_A': 'Diabetes only during pregnancy',
        'DIBTYPE_A': 'Type of diabetes',
        'DIBPILL_A': 'Take diabetes pills',
        'DIBINS_A': 'Take insulin',
        'DIBINSTIME_A': 'Time taking insulin',
        'DIBINSSTOP_A': 'Ever stopped insulin',
        'DIBINSSTYR_A': 'Years taking insulin',
        'DIBGLP_A': 'Take GLP-1 medication',
        'DIBAGETC_A': 'Age when told had diabetes',
        'DIFYRSTC1_A': 'Years since diabetes diagnosis',
        
        # OTHER CONDITIONS
        'ARTHEV_A': 'Ever told had arthritis',
        'HEPEV_A': 'Ever told had hepatitis',
        'LIVEREV_A': 'Ever told had liver condition',
        'CROHNSEV_A': 'Ever told had Crohns disease',
        'ULCCOLEV_A': 'Ever told had ulcerative colitis',
        'PSOREV_A': 'Ever told had psoriasis',
        'CFSEV_A': 'Ever told had chronic fatigue',
        'CFSNOW_A': 'Currently have chronic fatigue',
        'COLDFLU12M_A': 'Cold/flu (12 months)',
        'DRYMTH12M_A': 'Dry mouth (12 months)',
        'MEDRXTRT_A': 'Medical treatment affects taste/smell',
        'KIDWEAKEV_A': 'Ever told had weak kidneys',
        
        # CANCER
        'CANEV_A': 'Ever had cancer',
        'NUMCAN_A': 'Number of different cancers',
        'BLADDCAN_A': 'Bladder cancer',
        'BLOODCAN_A': 'Blood cancer',
        'BONECAN_A': 'Bone cancer',
        'BRAINCAN_A': 'Brain cancer',
        'BREASCAN_A': 'Breast cancer',
        'CERVICAN_A': 'Cervical cancer',
        'COLONCAN_A': 'Colon cancer',
        'ESOPHCAN_A': 'Esophageal cancer',
        'GALLBCAN_A': 'Gallbladder cancer',
        'LARYNCAN_A': 'Larynx cancer',
        'LEUKECAN_A': 'Leukemia',
        'LIVERCAN_A': 'Liver cancer',
        'LUNGCAN_A': 'Lung cancer',
        'LYMPHCAN_A': 'Lymphoma',
        'MELANCAN_A': 'Melanoma',
        'MOUTHCAN_A': 'Mouth/tongue/lip cancer',
        'OVARYCAN_A': 'Ovarian cancer',
        'PANCRCAN_A': 'Pancreatic cancer',
        'PROSTCAN_A': 'Prostate cancer',
        'RECTUCAN_A': 'Rectal cancer',
        'SKNMCAN_A': 'Skin melanoma',
        'SKNNMCAN_A': 'Skin non-melanoma',
        'SKNDKCAN_A': 'Skin cancer (unknown type)',
        'THYROCAN_A': 'Thyroid cancer',
        'UTERUCAN_A': 'Uterine cancer',
        'THROACAN_A': 'Throat cancer',
        'STOMACAN_A': 'Stomach cancer',
        'HDNCKCAN_A': 'Head/neck cancer',
        'COLRCCAN_A': 'Colorectal cancer',
        'OTHERCANP_A': 'Other cancer',
        
        # FUNCTIONAL LIMITATIONS
        'DIFF_A': 'Any functional difficulty',
        'ANYDIFF_A': 'Any difficulty',
        'DISAB3_A': 'Disability status',
        'VISIONDF_A': 'Vision difficulty',
        'WEARGLSS_A': 'Wear glasses/contacts',
        'HEARINGDF_A': 'Hearing difficulty',
        'HEARAID_A': 'Use hearing aid',
        'HEARAIDFR_A': 'Hearing aid frequency',
        'HEARQTRM_A': 'Hearing difficulty (quiet)',
        'HEARNYRM_A': 'Hearing difficulty (noisy)',
        'WLK100_A': 'Difficulty walking 100 yards',
        'WLK13M_A': 'Difficulty walking 1/3 mile',
        'STEPS_A': 'Difficulty climbing steps',
        'EQUIP_A': 'Use mobility equipment',
        'CANEWLKR_A': 'Use cane/walker',
        'WCHAIR_A': 'Use wheelchair',
        'PERASST_A': 'Need personal assistance',
        'COMDIFF_A': 'Difficulty communicating',
        'COMUSESL_A': 'Use sign language',
        'COGMEMDFF_A': 'Cognitive memory difficulty',
        'UPPSLFCR_A': 'Difficulty with self-care',
        'UPPRAISE_A': 'Difficulty raising arms',
        'UPPOBJCT_A': 'Difficulty using hands',
        
        # TASTE & SMELL
        'SMELLDF_A': 'Smell difficulty',
        'SMELLCOMP_A': 'Cannot smell',
        'SMELLPHT_A': 'Phantom smells',
        'SMELLPAR_A': 'Partial smell loss',
        'TASTEDF_A': 'Taste difficulty',
        'TASTECOMP_A': 'Cannot taste',
        'TASTEFLAV_A': 'Wrong flavor',
        'TASTEUNW_A': 'Unpleasant taste',
        'TSTSMHP2_A': 'Taste/smell affects enjoyment',
        'TSTSMLAST_A': 'Duration of taste/smell problem',
        
        # SMOKING
        'SMKEV_A': 'Ever smoked 100+ cigarettes',
        'SMKNOW_A': 'Currently smoke',
        'SMKAGE_A': 'Age started smoking',
        'CIGNOW_A': 'Currently smoke (frequency)',
        'SMK30D_A': 'Smoked (30 days)',
        'CIG30D_A': 'Days smoked (30 days)',
        'SMKCIGST_A': 'Cigarette smoking status',
        'MENTHOLC_A': 'Smoke menthol cigarettes',
        'SMKQT12M_A': 'Tried to quit (12 months)',
        'SMKQTTP_A': 'Quit attempts (12 months)',
        'SMKQTY_A': 'Cigarettes per day',
        'SMKQTNP_A': 'Number of quit attempts',
        'ECIGEV_A': 'Ever used e-cigarettes',
        'ECIGNOW_A': 'Currently use e-cigarettes',
        'SMKECIGST_A': 'E-cigarette status',
        'CIGAREV_A': 'Ever smoked cigars',
        'CIGARCUR_A': 'Currently smoke cigars',
        'CIGAR30D_A': 'Cigars (30 days)',
        
        # ALCOHOL
        'DRKLIFE_A': 'Ever had 12+ drinks',
        'DRKSTAT_A': 'Alcohol drinking status',
        'DRK12MN_A': 'Days drank (12 months)',
        'DRK12MTP_A': 'Time period drinking',
        'DRKAVG12M_A': 'Average drinks per day',
        'DRK12ANYR_A': 'Drank (12 months)',
        'DRKBNG12M_A': 'Binge drinking (12 months)',
        'DRK12MYR_A': 'Drank past year',
        'DRK12MWK_A': 'Days per week drank',
        'DRKANY30D_A': 'Drank (30 days)',
        'DRKBNG30D_A': 'Binge drinking (30 days)',
        'DRKHVY12M_A': 'Heavy drinking (12 months)',
        'DRKADVISE1_A': 'Doctor advised about alcohol',
        
        # PHYSICAL ACTIVITY
        'PA18_02R_A': 'Meets physical activity guidelines',
        'PA18_05R_A': 'Physical activity level',
        'VIGFREQW_A': 'Vigorous activity frequency/week',
        'VIGMIN_A': 'Minutes vigorous activity',
        'MODFREQW_A': 'Moderate activity frequency/week',
        'MODMIN_A': 'Minutes moderate activity',
        'STRFREQW_A': 'Strength training frequency/week',
        'WLKTRAN_A': 'Walk for transportation',
        'WLKTRANDAY_A': 'Days/week walk for transport',
        'WLKTRANTPD_A': 'Time/day walk for transport',
        'WLKTRANTC_A': 'Total minutes/week walk transport',
        'WLKLEIS_A': 'Walk for leisure',
        'WLKLEISDAY_A': 'Days/week walk leisure',
        'WLKLEISTPD_A': 'Time/day walk leisure',
        'WLKLEISTC_A': 'Total minutes/week walk leisure',
        
        # WALKABILITY
        'ROADSWLK_A': 'Streets have sidewalks',
        'SHOPSWLK_A': 'Shops within walking distance',
        'TRANSITWLK_A': 'Transit within walking distance',
        'FUNWLK_A': 'Fun things within walking distance',
        'RELAXWLK_A': 'Relaxing to walk',
        'SIDEWLK_A': 'Sidewalks maintained',
        'TRAFFICWLK_A': 'Heavy traffic',
        'CRIMEWLK_A': 'Crime makes walking unsafe',
        'ANIMALWLK_A': 'Loose dogs',
        'WEATHERWLK_A': 'Weather difficult',
        'PEOPLEWLK_A': 'See people walking',
        'ADVACTIVE_A': 'Doctor advised physical activity',
        'HOMEWLK_A': 'Neighborhood walkability',
        
        # SLEEP
        'SLPHOURS_A': 'Hours sleep per night',
        'SLPREST_A': 'Feel rested',
        'SLPFLL_A': 'Difficulty falling asleep',
        'SLPSTY_A': 'Difficulty staying asleep',
        'SLPMED1_A': 'Use sleep medication',
        'SLPMED2_A': 'Sleep medication frequency',
        'SLPMED3_A': 'Prescription sleep medication',
        
        # BODY MEASUREMENTS
        'HEIGHTTC_A': 'Height (inches)',
        'WEIGHTLBTC_A': 'Weight (pounds)',
        'BMICAT_A': 'BMI category',
        'BMICATD_A': 'BMI category (detailed)',
        
        # VACCINATIONS
        'SHTFLU12M_A': 'Flu shot (12 months)',
        'SHTCVD191_A': 'COVID-19 vaccination',
        'SHTPNUEV_A': 'Pneumonia vaccine',
        'SHTSHINGL1_A': 'Shingles vaccine',
        
        # COVID-19
        'EVERCOVD_A': 'Ever had COVID-19',
        'LONGCOVD2_A': 'Currently have long COVID',
        'SYMPNOW1_A': 'COVID symptoms now',
        
        # HEALTHCARE ACCESS
        'HICOV_A': 'Health insurance coverage',
        'NOTCOV_A': 'Currently uninsured',
        'PRIVATE_A': 'Private insurance',
        'MEDICARE_A': 'Medicare',
        'MEDICAID_A': 'Medicaid',
        'CHIP_A': 'CHIP',
        'MILITARY_A': 'Military healthcare',
        'IHS_A': 'Indian Health Service',
        'OTHPUB_A': 'Other public coverage',
        'OTHGOV_A': 'Other government coverage',
        
        # HEALTHCARE UTILIZATION
        'USUALPL_A': 'Have usual place for care',
        'LASTDR_A': 'Time since last saw doctor',
        'WELLNESS_A': 'Had wellness visit',
        'HOSPONGT_A': 'Hospitalized (12 months)',
        'MEDDL12M_A': 'Delayed care (12 months)',
        'MEDNG12M_A': 'Needed care but did not get',
        'EMERG12MTC_A': 'ER visits (12 months)',
        'URGCC12MTC_A': 'Urgent care visits (12 months)',
        'RETAILHC12MTC_A': 'Retail clinic visits (12 months)',
        
        # MEDICATIONS
        'RX12M_A': 'Prescription medication (12 months)',
        'RXSK12M_A': 'Skipped medication (cost)',
        'RXLS12M_A': 'Took less medication (cost)',
        'RXDL12M_A': 'Delayed prescription (cost)',
        'RXDG12M_A': 'Asked for lower cost medication',
        
        # MEDICAL COSTS
        'PAYBLL12M_A': 'Problems paying medical bills',
        'PAYNOBLLNW_A': 'Unable to pay medical bills',
        'PAYWORRY_A': 'Worry about medical bills',
        
        # EMPLOYMENT
        'EMPLASTWK_A': 'Worked last week',
        'EMPNOWRK_A': 'Have job but not working',
        'EMPWHYNOT_A': 'Reason not working',
        'WORKHEALTH_A': 'Health affects work',
        'WRKHLTHFC_A': 'Work health factors',
        'EMPWRKLSW1_A': 'Worked last week (detailed)',
        'EMPWRKFT1_A': 'Work full-time',
        'EMPWKHRS3_A': 'Hours worked per week',
        'REPSTRAIN_A': 'Repetitive strain injury',
        'REPLIMIT_A': 'Work limited by strain',
        'REPWRKDYTC_A': 'Days missed (strain)',
        'SCHDYMSSTC_A': 'School days missed',
        
        # INJURIES
        'ANYINJURY_A': 'Any injury (3 months)',
        'INJLIMIT_A': 'Injury limits activities',
        'INJHOME_A': 'Injury at home',
        'INJWORK_A': 'Injury at work',
        'INJSPORTS_A': 'Injury during sports',
        'INJFALL_A': 'Injury was fall',
        'INJMOTOR_A': 'Motor vehicle injury',
        'INJSAWDOC_A': 'Saw doctor for injury',
        'INJER_A': 'ER for injury',
        'INJHOSP_A': 'Hospitalized for injury',
        'INJWRKDYTC_A': 'Days missed work (injury)',
        'NUMINJTC_A': 'Number of injuries',
        
        # FOOD SECURITY
        'FSNAP12M_A': 'SNAP/food stamps (12 months)',
        'FSNAP30D_A': 'Currently receive SNAP',
        'FWIC12M_A': 'WIC (12 months)',
        'FDSRUNOUT_A': 'Worried food would run out',
        'FDSLAST_A': 'Food did not last',
        'FDSBALANCE_A': 'Could not afford balanced meals',
        'FDSSKIP_A': 'Skip meals (money)',
        'FDSLESS_A': 'Ate less',
        'FDSHUNGRY_A': 'Hungry but did not eat',
        'FDSCAT3_A': 'Food security (3 categories)',
        'FDSCAT4_A': 'Food security (4 categories)',
        
        # HOUSING
        'HOUYRSLIV_A': 'Years in residence',
        'HOUTENURE_A': 'Housing tenure (own/rent)',
        'HOUSECOST_A': 'Monthly housing cost',
        'TRANSPOR_A': 'Transportation access',
        
        # INCOME
        'INCWRKO_A': 'Income from work',
        'INCINTER_A': 'Interest/dividend income',
        'INCSSRR_A': 'Social Security retirement',
        'INCSSISSDI_A': 'SSI/SSDI income',
        'INCWELF_A': 'Welfare income',
        'INCRETIRE_A': 'Retirement income',
        'POVRATTC_A': 'Poverty ratio',
        'RATCAT_A': 'Poverty ratio category',
        
        # MILITARY/VETERAN
        'AFVET_A': 'Veteran status',
        'COMBAT_A': 'Combat zone service',
        'VADISB_A': 'VA disability rating',
        'VAHOSP_A': 'VA healthcare',
        
        # CITIZENSHIP
        'NATUSBORN_A': 'Born in US',
        'YRSINUS_A': 'Years in US',
        'CITZNSTP_A': 'Citizenship status',
        'LANGHM_A': 'Language at home',
        
        # SCHOOL
        'SCHCURENR_A': 'Currently in school',
        
        # PREGNANCY
        'PREGNOW_A': 'Currently pregnant',
        'LIVEBIRTH_A': 'Ever had live birth',
        
        # ALLERGIES
        'CURRESP_A': 'Current respiratory allergy',
        'CURFOOD_A': 'Current food allergy',
        'CURSKIN_A': 'Current skin allergy',
        
        # SUN EXPOSURE
        'SUNTAN1_A': 'Intentionally tan',
        'ANYSBURN1_A': 'Sunburn (12 months)',
        
        # MISC
        'TRAVEL_A': 'Difficulty traveling',
        'NUMBRN1TC_A': 'Number born',
        'AVGNUMCIG_A': 'Average cigarettes per day',
    }
    
    return nhis_dict


def save_dictionary(dictionary, formats=['json', 'pickle', 'csv']):
    """Save dictionary in multiple formats."""
    
    if 'json' in formats:
        with open('nhis_variable_dictionary.json', 'w') as f:
            json.dump(dictionary, f, indent=2)
        print("✓ Saved: nhis_variable_dictionary.json")
    
    if 'pickle' in formats:
        with open('nhis_variable_dictionary.pkl', 'wb') as f:
            pickle.dump(dictionary, f)
        print("✓ Saved: nhis_variable_dictionary.pkl")
    
    if 'csv' in formats:
        df = pd.DataFrame([
            {'Variable_Code': k, 'Description': v}
            for k, v in sorted(dictionary.items())
        ])
        df.to_csv('nhis_variable_dictionary.csv', index=False)
        print("✓ Saved: nhis_variable_dictionary.csv")


def get_readable_name(code, dictionary=None):
    """Get readable name for a variable code."""
    if dictionary is None:
        dictionary = create_nhis_dictionary()
    return dictionary.get(code, code)


def get_category_variables(category, dictionary=None):
    """Get all variables in a category."""
    if dictionary is None:
        dictionary = create_nhis_dictionary()
    
    category_lower = category.lower()
    return {
        code: desc for code, desc in dictionary.items()
        if category_lower in desc.lower()
    }


# Main execution
if __name__ == "__main__":
    print("="*80)
    print("NHIS VARIABLE DICTIONARY CREATOR")
    print("="*80)
    
    # Create dictionary
    nhis_dict = create_nhis_dictionary()
    print(f"\n✓ Created dictionary with {len(nhis_dict)} variables")
    
    # Save in all formats
    print("\nSaving dictionary...")
    save_dictionary(nhis_dict, formats=['json', 'pickle', 'csv'])
    
    # Examples
    print("\n" + "="*80)
    print("USAGE EXAMPLES")
    print("="*80)
    
    print("\n1. Load and use in Python:")
    print("   import json")
    print("   with open('nhis_variable_dictionary.json') as f:")
    print("       var_dict = json.load(f)")
    print("   print(var_dict['K6SPD_A'])")
    
    print("\n2. Rename DataFrame columns:")
    print("   df_readable = df.rename(columns=var_dict)")
    
    print("\n3. Use in plots:")
    print("   plt.xlabel(var_dict.get('AGEP_A', 'Age'))")
    print("   plt.ylabel(var_dict.get('K6SPD_A', 'K6 Score'))")
    
    print("\n4. Filter by category:")
    print("   mental_health = get_category_variables('mental health')")
    
    # Show sample mental health variables
    print("\n" + "="*80)
    print("MENTAL HEALTH VARIABLES (Sample)")
    print("="*80)
    mh_vars = get_category_variables('mental', nhis_dict)
    for i, (code, desc) in enumerate(list(mh_vars.items())[:10]):
        print(f"  {code:15s} -> {desc}")
    if len(mh_vars) > 10:
        print(f"  ... and {len(mh_vars) - 10} more")
    
    print("\n" + "="*80)
    print("COMPLETE! Dictionary ready to use.")
    print("="*80)
