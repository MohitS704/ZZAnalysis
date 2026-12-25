from ZZAnalysis.NanoAnalysis.tools import setConf
#This file contains probabilities for higgs structure in gluon-fusion
__probs = []

for lambda_val in (150, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1500, 2000, 3000):
    __probs += [
        {   
            'Name': f'GG__kappa_bot_1__kappa_top_1__ghz1_1__nFF_2__LambdaFF_{lambda_val}__SIG',
            'context': 'LHE',
            'Process': 'HSMHiggs',
            'Production': 'ZZGG',
            'MatrixElement': 'MCFM',
            'Prod': False,
            'Dec': True,
            'computeprop': False,
            'addPmavjj': False,
            'separatewwzz': True,
            'Couplings': {   
                'ghz1': [1.0, 0.0],
                'kappa_bot': [1.0, 0.0],
                'kappa_top': [1.0, 0.0],
                "n_ff1": 2,
                "Lambda_ff1": lambda_val
            }
        },
        {   
            'Name': f'GG__kappa_bot_1__kappa_top_1__ghz1_1__nFF_2__LambdaFF_{lambda_val}__BSI',
            'context': 'LHE',
            'Process': 'bkgZZ_SMHiggs',
            'Production': 'ZZGG',
            'MatrixElement': 'MCFM',
            'Prod': False,
            'Dec': True,
            'computeprop': False,
            'addPmavjj': False,
            'separatewwzz': True,
            'Couplings': {   
                'ghz1': [1.0, 0.0],
                'kappa_bot': [1.0, 0.0],
                'kappa_top': [1.0, 0.0],
                "n_ff1": 2,
                "Lambda_ff1": lambda_val
            }
        }
    ]

for __prob in __probs:
    setConf("probabilities", __prob, append=True)

del __probs, __prob, lambda_val