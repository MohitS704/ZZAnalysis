from ZZAnalysis.NanoAnalysis.tools import setConf
#This file contains probabilities that are NOT in VBS_Reco.py
__probs = [   
    {   'Name': 'Reco__GG__BKG',
        'context': 'Reco',
        'Process': 'bkgZZ',
        'Production': 'ZZGG',
        'MatrixElement': 'MCFM',
        'Prod': False,
        'Dec': True,
        'Couplings': {},
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True
    },
    {'Name': 'Reco__QQB__BKG',
        'context': 'Reco',
        'Process': 'bkgZZ',
        'Production': 'ZZQQB',
        'MatrixElement': 'MCFM',
        'Prod': False,
        'Dec': True,
        'Couplings': {},
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True
    },

    {   'Name': 'Reco__GG__kappa_bot_1__kappa_top_1__ghz1_1__SIG',
        'context': 'Reco',
        'Process': 'HSMHiggs',
        'Production': 'ZZGG',
        'MatrixElement': 'MCFM',
        'Prod': False,
        'Dec': True,
        'Couplings': {
            "ghz1": [
                1,
                0
            ],
            "kappa_top": [
                1,
                0
            ],
            "kappa_bot": [
                1,
                0
            ]
        },
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True
    },

    {   'Name': 'Reco__GG__kappa_bot_1__kappa_top_1__ghz1_1__BSI',
        'context': 'Reco',
        'Process': 'bkgZZ_SMHiggs',
        'Production': 'ZZGG',
        'MatrixElement': 'MCFM',
        'Prod': False,
        'Dec': True,
        'Couplings': {
            "ghz1": [
                1,
                0
            ],
            "kappa_top": [
                1,
                0
            ],
            "kappa_bot": [
                1,
                0
            ]
        },
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True
    },

    {   'Name': 'Reco__EW__ghv1_1__SIG',
        'context': 'Reco',
        'Process': 'HSMHiggs',
        'Production': 'JJEW',
        'MatrixElement': 'MCFM',
        'Prod': True,
        'Dec': True,
        'Couplings': {
            "ghz1": [
                1,
                0
            ],
            "ghw1" : [
                1,
                0
            ]
        },
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True
    },
    {   'Name': 'Reco__EW__ghv1_1__BKG',
        'context': 'Reco',
        'Process': 'bkgZZ',
        'Production': 'JJEW',
        'MatrixElement': 'MCFM',
        'Prod': True,
        'Dec': True,
        'Couplings': {},
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True
    },
    ]
    
for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob

setConf("bestCandByMELA", True)
setConf("MUON_ID_BYMVA", True)