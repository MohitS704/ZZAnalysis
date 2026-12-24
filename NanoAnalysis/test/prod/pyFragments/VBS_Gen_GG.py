from ZZAnalysis.NanoAnalysis.tools import setConf
__probs = [   
    {   'Name': 'GG__kappa_top_1__kappa_bot_1__ghz1_1__BSI',
        'context': 'LHE',
        'Process': 'bkgZZ_SMHiggs',
        'Production': 'ZZGG',
        'MatrixElement': 'MCFM',
        'Prod': False,
        'Dec': True,
        'computeprop': False,
        'addPmavjj': False,
        'separatewwzz': True,
        'Couplings': {   'ghz1': [1.0, 0.0],
                         'ghz1_prime2': [0.0, 0.0],
                         'ghw1': [1.0, 0.0],
                         'ghg2': [0.0, 0.0],
                         'ghz2': [0.0, 0.0],
                         'ghz4': [0.0, 0.0],
                         'ghw2': [0.0, 0.0],
                         'ghw4': [0.0, 0.0],
                         'ghzgs1_prime2': [0.0, 0.0],
                         'ghzgs2': [0.0, 0.0],
                         'ghgsgs2': [0.0, 0.0],
                         'ghw1_prime2': [0.0, 0.0],
                         'ghzgs4': [0.0, 0.0],
                         'ghg4': [0.0, 0.0],
                         'ghgsgs4': [0.0, 0.0],
                         'kappa_bot': [1.0, 0.0],
                         'kappa_top': [1.0, 0.0]}},
]

for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob