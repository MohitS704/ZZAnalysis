from ZZAnalysis.NanoAnalysis.tools import setConf
__probs = [   
    {   'Name': 'Reco__JJQCD__BKG',
        'context': 'Reco',
        'Process': 'bkgZZ',
        'Production': 'JJQCD',
        'MatrixElement': 'MCFM',
        'Prod': True,
        'Dec': True,
        'Couplings': {},
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True},
    {'Name': 'Reco__JJEW__BSI',
        'context': 'Reco',
        'Process': 'bkgZZ_SMHiggs',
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
    {   'Name': 'Reco__JJVBF__BSI',
        'context': 'Reco',
        'Process': 'bkgZZ_SMHiggs',
        'Production': 'JJVBF',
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
        'separatewwzz': True},
    {   'Name': 'Reco__JJZH__BSI',
        'context': 'Reco',
        'Process': 'bkgZZ_SMHiggs',
        'Production': 'Had_ZH',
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
        'separatewwzz': True},
    {   'Name': 'Reco__JJWH__BSI',
        'context': 'Reco',
        'Process': 'bkgZZ_SMHiggs',
        'Production': 'Had_WH',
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
        'separatewwzz': True},
    ]
    
for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob

setConf("bestCandByMELA", True)
setConf("MUON_ID_BYMVA", True)