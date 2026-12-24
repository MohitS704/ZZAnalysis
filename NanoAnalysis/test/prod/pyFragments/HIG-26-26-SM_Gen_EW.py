from ZZAnalysis.NanoAnalysis.tools import setConf
__probs = [   
    {   'Name': 'EW__ghv1_1__BKG',
        'context': 'LHE',
        'Process': 'bkgZZ',
        'Production': 'JJEW',
        'MatrixElement': 'MCFM',
        'Prod': True,
        'Dec': True,
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True,
        'Couplings': {   
            'ghz1': [1.0, 0.0],
            'ghw1': [1.0, 0.0],
        }
    },
    {   'Name': 'EW__ghv1_1__SIG',
        'context': 'LHE',
        'Process': 'HSMHiggs',
        'Production': 'JJEW',
        'MatrixElement': 'MCFM',
        'Prod': True,
        'Dec': True,
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True,
        'Couplings': {   
            'ghz1': [1.0, 0.0],
            'ghw1': [1.0, 0.0],
        }
    },
    {   'Name': 'EW__ghz1_1__SIG',
        'context': 'LHE',
        'Process': 'HSMHiggs',
        'Production': 'JJEW',
        'MatrixElement': 'MCFM',
        'Prod': True,
        'Dec': True,
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True,
        'Couplings': {   
            'ghz1': [1.0, 0.0],
            'ghw1': [0.0, 0.0],
        }
    },
    {   'Name': 'EW__ghv1_1__WWHOnly__SIG',
        'context': 'LHE',
        'Process': 'HSMHiggs',
        'Production': 'JJEW',
        'MatrixElement': 'MCFM',
        'Prod': True,
        'Dec': True,
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True,
        "zzh_prod_mcfm": False,
        'Couplings': {   
            'ghz1': [1.0, 0.0],
            'ghw1': [1.0, 0.0],
        }
    },
    {   'Name': 'EW__ghz1_1__BSI',
        'context': 'LHE',
        'Process': 'bkgZZ_SMHiggs',
        'Production': 'JJEW',
        'MatrixElement': 'MCFM',
        'Prod': True,
        'Dec': True,
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True,
        'Couplings': {   
            'ghz1': [1.0, 0.0],
            'ghw1': [0.0, 0.0],
        }
    }
]

for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob