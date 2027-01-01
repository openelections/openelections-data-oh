import pandas

MAIN_COLS = ['county_name', 'state_precinct_code',
             'us_congress_district']

MAIN_COLS_RENAME = ['county', 'precinct', 'district']

PARTIES = {'Ted Strickland': 'Democratic',
           'J. Kenneth Blackwell': 'Republican',
           'Robert Fitrakis': 'Non-partisan',
           'William S. Peirce': 'Non-partisan',
           'Marc Dann': 'Democratic',
           'Betty Montgomery': 'Republican',
           'Barbara Sykes': 'Democratic',
           'Mary Taylor': 'Republican',
           'Jennifer L. Brunner': 'Democratic',
           'John A. Eastman': 'Non-partisan',
           'Greg Hartmann': 'Republican',
           'Timothy J. Kettler': 'Non-partisan',
           }

DF = pd.read_csv('gen06statewide.csv')


def make_gov_df(df=DF):
    df_gov = df[MAIN_COLS + ['gov_d_strickland', 'gov_r_blackwell',
                             'gov_fitrakis', 'gov_peirce']]
    df_gov.columns = MAIN_COLS_RENAME + ['Ted Strickland', 'J. Kenneth Blackwell',
                      'Robert Fitrakis', 'William S. Peirce']


    df_gov = (pd.melt(df_gov, id_vars=MAIN_COLS_RENAME, value_vars=list(df_gov.columns[3:])))
    df_gov.columns = MAIN_COLS_RENAME + ['candidate', 'votes']
    df_gov = df_gov.dropna(subset=['votes'])
    df_gov['office'] = 'Governor/LtGovernor'
    return df_gov

def make_ag_df(df=DF):
    df_ag = df[MAIN_COLS + ['ag_d_dann', 'ag_r_montgomery']]
    df_ag.columns = MAIN_COLS_RENAME + ['Marc Dann', 'Betty Montgomery']

    df_ag = (pd.melt(df_ag, id_vars=MAIN_COLS_RENAME, value_vars=list(df_ag.columns[3:])))
    df_ag.columns = MAIN_COLS_RENAME + ['candidate', 'votes']
    df_ag = df_ag.dropna(subset=['votes'])
    df_ag['office'] = 'Attorney General'
    return df_ag

def make_aud_df(df=DF):
    df_aud = df[MAIN_COLS + ['aud_d_sykes', 'aud_r_taylor']]
    df_aud.columns = MAIN_COLS_RENAME + ['Barbara Sykes', 'Mary Taylor']

    df_aud = (pd.melt(df_aud, id_vars=MAIN_COLS_RENAME, value_vars=list(df_aud.columns[3:])))
    df_aud.columns = MAIN_COLS_RENAME + ['candidate', 'votes']
    df_aud = df_aud.dropna(subset=['votes'])
    df_aud['office'] = 'State Auditor'
    return df_aud

def make_sos_df(df=DF):
    df_sos = df[MAIN_COLS + ['sos_d_brunner', 'sos_r_hartman', 'sos_eastman', 'sos_kettler']]
    df_sos.columns = MAIN_COLS_RENAME + ['Jennifer L. Brunner',
                                         'Greg Hartman',
                                         'John A. Eastman',
                                         'Timothy J. Kettler']
    df_sos = (pd.melt(df_sos, id_vars=MAIN_COLS_RENAME, value_vars=list(df_sos.columns[3:])))
    df_sos.columns = MAIN_COLS_RENAME + ['candidate', 'votes']
    df_sos = df_sos.dropna(subset=['votes'])
    df_sos['office'] = 'Secretary of State'
    return df_sos
