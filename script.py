def predict_churn(international_plan=None,
                  total_day_minutes=None,
                  total_day_charge=None,
                  total_eve_minutes=None,
                  customer_service_calls=None):
    """ Predictor for Churn from model/69b07e5a413e81fcc91eca10

        A dataset relating characteristics of telephony account features and usage and whether or not the customer churned.
        Source
        Churn Data Set[*] from Discovering Knowledge in Data: An Introduction to Data Mining[*]
        
        [*]Churn Data Set: http://www.dataminingconsultant.com/data/churn.txt
        [*]Discovering Knowledge in Data: An Introduction to Data Mining: http://www.dataminingconsultant.com/DKD.htm
    """
    if (total_day_charge is None):
        return 'False'
    if (total_day_charge > 43.4277):
        if (total_eve_minutes is None):
            return 'True'
        if (total_eve_minutes > 183.48994):
            if (total_day_charge > 48.4075):
                if (total_day_charge > 54.14):
                    return 'True'
                if (total_day_charge <= 54.14):
                    if (total_day_charge > 51.96):
                        if (total_day_charge > 52.96):
                            return 'True'
                        if (total_day_charge <= 52.96):
                            return 'False'
                    if (total_day_charge <= 51.96):
                        if (total_eve_minutes > 304.95):
                            return 'False'
                        if (total_eve_minutes <= 304.95):
                            if (total_eve_minutes > 247.2):
                                return 'True'
                            if (total_eve_minutes <= 247.2):
                                if (total_eve_minutes > 239.3):
                                    return 'False'
                                if (total_eve_minutes <= 239.3):
                                    return 'True'
            if (total_day_charge <= 48.4075):
                if (total_eve_minutes > 224.28571):
                    if (total_day_charge > 47.9775):
                        return 'False'
                    if (total_day_charge <= 47.9775):
                        if (total_eve_minutes > 259.6):
                            return 'True'
                        if (total_eve_minutes <= 259.6):
                            if (total_day_charge > 44.1975):
                                if (total_eve_minutes > 229.1):
                                    if (total_eve_minutes > 229.55):
                                        return 'True'
                                    if (total_eve_minutes <= 229.55):
                                        return 'False'
                                if (total_eve_minutes <= 229.1):
                                    return 'True'
                            if (total_day_charge <= 44.1975):
                                return 'False'
                if (total_eve_minutes <= 224.28571):
                    if (total_eve_minutes > 216):
                        return 'False'
                    if (total_eve_minutes <= 216):
                        if (total_day_charge > 47.7075):
                            return 'False'
                        if (total_day_charge <= 47.7075):
                            if (total_day_charge > 44.755):
                                if (total_day_charge > 47.225):
                                    return 'True'
                                if (total_day_charge <= 47.225):
                                    if (total_eve_minutes > 205.9):
                                        return 'True'
                                    if (total_eve_minutes <= 205.9):
                                        if (total_eve_minutes > 202.7):
                                            return 'False'
                                        if (total_eve_minutes <= 202.7):
                                            if (total_day_charge > 46.855):
                                                return 'True'
                                            if (total_day_charge <= 46.855):
                                                if (total_day_charge > 46.32):
                                                    return 'False'
                                                if (total_day_charge <= 46.32):
                                                    if (total_eve_minutes > 195.7):
                                                        return 'False'
                                                    if (total_eve_minutes <= 195.7):
                                                        return 'True'
                            if (total_day_charge <= 44.755):
                                return 'False'
        if (total_eve_minutes <= 183.48994):
            if (total_day_charge > 48.2075):
                if (total_eve_minutes > 167.3):
                    return 'True'
                if (total_eve_minutes <= 167.3):
                    if (total_day_charge > 53.69):
                        return 'True'
                    if (total_day_charge <= 53.69):
                        return 'False'
            if (total_day_charge <= 48.2075):
                if (international_plan is None):
                    return 'False'
                if (international_plan == 'No'):
                    if (total_eve_minutes > 157.6):
                        if (total_eve_minutes > 159.4):
                            return 'False'
                        if (total_eve_minutes <= 159.4):
                            return 'True'
                    if (total_eve_minutes <= 157.6):
                        return 'False'
                if (international_plan == 'Yes'):
                    if (total_eve_minutes > 167.7):
                        return 'False'
                    if (total_eve_minutes <= 167.7):
                        return 'True'
    if (total_day_charge <= 43.4277):
        if (customer_service_calls is None):
            return 'False'
        if (customer_service_calls > 3):
            if (total_day_charge > 26.95025):
                if (total_eve_minutes is None):
                    return 'False'
                if (total_eve_minutes > 151.92):
                    if (total_day_charge > 29.58):
                        if (international_plan is None):
                            return 'False'
                        if (international_plan == 'No'):
                            if (total_day_charge > 40.97083):
                                return 'False'
                            if (total_day_charge <= 40.97083):
                                if (total_day_charge > 30.66583):
                                    return 'False'
                                if (total_day_charge <= 30.66583):
                                    return 'False'
                        if (international_plan == 'Yes'):
                            if (total_eve_minutes > 243.05):
                                return 'True'
                            if (total_eve_minutes <= 243.05):
                                return 'False'
                    if (total_day_charge <= 29.58):
                        if (total_eve_minutes > 211.75):
                            return 'False'
                        if (total_eve_minutes <= 211.75):
                            return 'True'
                if (total_eve_minutes <= 151.92):
                    if (total_day_charge > 33.235):
                        if (total_eve_minutes > 135.1):
                            return 'False'
                        if (total_eve_minutes <= 135.1):
                            return 'True'
                    if (total_day_charge <= 33.235):
                        return 'True'
            if (total_day_charge <= 26.95025):
                if (total_eve_minutes is None):
                    return 'True'
                if (total_eve_minutes > 231.85):
                    if (total_day_charge > 20.485):
                        return 'False'
                    if (total_day_charge <= 20.485):
                        return 'True'
                if (total_eve_minutes <= 231.85):
                    if (total_day_charge > 24.47875):
                        return 'True'
                    if (total_day_charge <= 24.47875):
                        return 'True'
        if (customer_service_calls <= 3):
            if (international_plan is None):
                return 'False'
            if (international_plan == 'No'):
                if (total_day_charge > 37.2646):
                    if (total_eve_minutes is None):
                        return 'False'
                    if (total_eve_minutes > 240.15714):
                        if (total_eve_minutes > 269):
                            if (total_day_charge > 37.695):
                                if (total_eve_minutes > 283.6):
                                    if (total_eve_minutes > 296.55):
                                        return 'True'
                                    if (total_eve_minutes <= 296.55):
                                        if (customer_service_calls > 1):
                                            return 'False'
                                        if (customer_service_calls <= 1):
                                            if (total_eve_minutes > 285.95):
                                                return 'True'
                                            if (total_eve_minutes <= 285.95):
                                                return 'False'
                                if (total_eve_minutes <= 283.6):
                                    return 'True'
                            if (total_day_charge <= 37.695):
                                return 'False'
                        if (total_eve_minutes <= 269):
                            if (total_day_charge > 40.345):
                                if (total_day_charge > 42.425):
                                    return 'True'
                                if (total_day_charge <= 42.425):
                                    if (total_day_charge > 41.745):
                                        return 'False'
                                    if (total_day_charge <= 41.745):
                                        return 'True'
                            if (total_day_charge <= 40.345):
                                return 'False'
                    if (total_eve_minutes <= 240.15714):
                        if (total_day_charge > 37.84917):
                            if (total_eve_minutes > 131.47857):
                                if (total_eve_minutes > 135.3475):
                                    if (total_eve_minutes > 165.10222):
                                        if (total_day_charge > 41.20762):
                                            if (total_eve_minutes > 204.55):
                                                return 'False'
                                            if (total_eve_minutes <= 204.55):
                                                return 'False'
                                        if (total_day_charge <= 41.20762):
                                            if (total_eve_minutes > 206.65):
                                                return 'False'
                                            if (total_eve_minutes <= 206.65):
                                                if (total_day_charge > 40.31633):
                                                    return 'False'
                                                if (total_day_charge <= 40.31633):
                                                    if (total_day_charge > 40.19167):
                                                        return 'False'
                                                    if (total_day_charge <= 40.19167):
                                                        if (total_day_charge > 39.055):
                                                            return 'False'
                                                        if (total_day_charge <= 39.055):
                                                            if (total_day_charge > 39.005):
                                                                return 'True'
                                                            if (total_day_charge <= 39.005):
                                                                return 'False'
                                    if (total_eve_minutes <= 165.10222):
                                        return 'False'
                                if (total_eve_minutes <= 135.3475):
                                    return 'False'
                            if (total_eve_minutes <= 131.47857):
                                return 'False'
                        if (total_day_charge <= 37.84917):
                            return 'False'
                if (total_day_charge <= 37.2646):
                    if (total_eve_minutes is None):
                        return 'False'
                    if (total_eve_minutes > 345.86):
                        return 'False'
                    if (total_eve_minutes <= 345.86):
                        if (total_eve_minutes > 166.48594):
                            if (total_day_charge > 35.60241):
                                if (total_eve_minutes > 248.95):
                                    if (total_eve_minutes > 249.5):
                                        return 'False'
                                    if (total_eve_minutes <= 249.5):
                                        return 'True'
                                if (total_eve_minutes <= 248.95):
                                    if (total_day_charge > 36.03167):
                                        if (total_day_charge > 36.2475):
                                            if (total_eve_minutes > 218.85):
                                                if (total_eve_minutes > 220.7):
                                                    return 'False'
                                                if (total_eve_minutes <= 220.7):
                                                    return 'True'
                                            if (total_eve_minutes <= 218.85):
                                                return 'False'
                                        if (total_day_charge <= 36.2475):
                                            if (total_eve_minutes > 181.8):
                                                return 'False'
                                            if (total_eve_minutes <= 181.8):
                                                return 'True'
                                    if (total_day_charge <= 36.03167):
                                        return 'False'
                            if (total_day_charge <= 35.60241):
                                if (total_day_charge > 13.4882):
                                    if (total_day_charge > 34.71805):
                                        return 'False'
                                    if (total_day_charge <= 34.71805):
                                        if (total_eve_minutes > 277.64):
                                            if (total_eve_minutes > 329.2):
                                                return 'False'
                                            if (total_eve_minutes <= 329.2):
                                                return 'False'
                                        if (total_eve_minutes <= 277.64):
                                            if (customer_service_calls > 2):
                                                if (total_day_charge > 26.25364):
                                                    if (total_day_charge > 26.54):
                                                        if (total_eve_minutes > 185.37333):
                                                            return 'False'
                                                        if (total_eve_minutes <= 185.37333):
                                                            return 'False'
                                                    if (total_day_charge <= 26.54):
                                                        return 'False'
                                                if (total_day_charge <= 26.25364):
                                                    return 'False'
                                            if (customer_service_calls <= 2):
                                                if (total_eve_minutes > 273.41818):
                                                    if (total_day_charge > 15.335):
                                                        return 'False'
                                                    if (total_day_charge <= 15.335):
                                                        return 'True'
                                                if (total_eve_minutes <= 273.41818):
                                                    if (total_day_minutes is None):
                                                        return 'False'
                                                    if (total_day_minutes > 200.17527):
                                                        return 'False'
                                                    if (total_day_minutes <= 200.17527):
                                                        if (total_day_charge > 20.04902):
                                                            if (total_eve_minutes > 198.38924):
                                                                if (total_day_charge > 27.66166):
                                                                    if (customer_service_calls > 0):
                                                                        if (total_day_charge > 32.27167):
                                                                            if (total_eve_minutes > 210.175):
                                                                                return 'False'
                                                                            if (total_eve_minutes <= 210.175):
                                                                                return 'False'
                                                                        if (total_day_charge <= 32.27167):
                                                                            if (total_day_charge > 32.03):
                                                                                return 'False'
                                                                            if (total_day_charge <= 32.03):
                                                                                if (total_day_minutes > 186.55):
                                                                                    return 'False'
                                                                                if (total_day_minutes <= 186.55):
                                                                                    if (total_day_charge > 31.6):
                                                                                        return 'False'
                                                                                    if (total_day_charge <= 31.6):
                                                                                        if (total_day_charge > 30.6):
                                                                                            if (total_eve_minutes > 259.35):
                                                                                                return 'True'
                                                                                            if (total_eve_minutes <= 259.35):
                                                                                                return 'False'
                                                                                        if (total_day_charge <= 30.6):
                                                                                            if (total_day_charge > 30.50667):
                                                                                                return 'True'
                                                                                            if (total_day_charge <= 30.50667):
                                                                                                if (total_eve_minutes > 251.6):
                                                                                                    return 'False'
                                                                                                if (total_eve_minutes <= 251.6):
                                                                                                    if (total_eve_minutes > 247.6):
                                                                                                        return 'False'
                                                                                                    if (total_eve_minutes <= 247.6):
                                                                                                        if (total_day_charge > 28.4925):
                                                                                                            if (total_day_charge > 30.4675):
                                                                                                                return 'True'
                                                                                                            if (total_day_charge <= 30.4675):
                                                                                                                if (total_eve_minutes > 210.05):
                                                                                                                    return 'False'
                                                                                                                if (total_eve_minutes <= 210.05):
                                                                                                                    return 'False'
                                                                                                        if (total_day_charge <= 28.4925):
                                                                                                            if (total_day_charge > 28.365):
                                                                                                                return 'True'
                                                                                                            if (total_day_charge <= 28.365):
                                                                                                                return 'False'
                                                                    if (customer_service_calls <= 0):
                                                                        if (total_day_charge > 33.6225):
                                                                            return 'False'
                                                                        if (total_day_charge <= 33.6225):
                                                                            return 'False'
                                                                if (total_day_charge <= 27.66166):
                                                                    if (total_day_charge > 25.91667):
                                                                        return 'False'
                                                                    if (total_day_charge <= 25.91667):
                                                                        if (total_day_charge > 25.77667):
                                                                            return 'False'
                                                                        if (total_day_charge <= 25.77667):
                                                                            if (total_eve_minutes > 229.485):
                                                                                return 'False'
                                                                            if (total_eve_minutes <= 229.485):
                                                                                if (total_eve_minutes > 225.325):
                                                                                    if (total_eve_minutes > 227.2):
                                                                                        return 'False'
                                                                                    if (total_eve_minutes <= 227.2):
                                                                                        return 'True'
                                                                                if (total_eve_minutes <= 225.325):
                                                                                    if (total_eve_minutes > 201.34):
                                                                                        return 'False'
                                                                                    if (total_eve_minutes <= 201.34):
                                                                                        return 'False'
                                                            if (total_eve_minutes <= 198.38924):
                                                                if (total_day_charge > 22.58722):
                                                                    if (customer_service_calls > 1):
                                                                        return 'False'
                                                                    if (customer_service_calls <= 1):
                                                                        if (total_eve_minutes > 191.46143):
                                                                            return 'False'
                                                                        if (total_eve_minutes <= 191.46143):
                                                                            if (total_eve_minutes > 190.6875):
                                                                                return 'False'
                                                                            if (total_eve_minutes <= 190.6875):
                                                                                if (total_eve_minutes > 171.5125):
                                                                                    return 'False'
                                                                                if (total_eve_minutes <= 171.5125):
                                                                                    return 'False'
                                                                if (total_day_charge <= 22.58722):
                                                                    return 'False'
                                                        if (total_day_charge <= 20.04902):
                                                            if (total_eve_minutes > 212.26667):
                                                                if (total_day_charge > 14.032):
                                                                    return 'False'
                                                                if (total_day_charge <= 14.032):
                                                                    return 'False'
                                                            if (total_eve_minutes <= 212.26667):
                                                                if (total_eve_minutes > 209.2875):
                                                                    return 'False'
                                                                if (total_eve_minutes <= 209.2875):
                                                                    if (total_day_charge > 17.77):
                                                                        return 'False'
                                                                    if (total_day_charge <= 17.77):
                                                                        return 'False'
                                if (total_day_charge <= 13.4882):
                                    if (total_day_charge > 13.25917):
                                        return 'False'
                                    if (total_day_charge <= 13.25917):
                                        return 'False'
                        if (total_eve_minutes <= 166.48594):
                            if (total_eve_minutes > 144.74167):
                                return 'False'
                            if (total_eve_minutes <= 144.74167):
                                if (total_eve_minutes > 139.42825):
                                    if (total_eve_minutes > 141):
                                        if (total_eve_minutes > 141.15):
                                            if (total_day_charge > 16.83):
                                                return 'False'
                                            if (total_day_charge <= 16.83):
                                                return 'False'
                                        if (total_eve_minutes <= 141.15):
                                            return 'True'
                                    if (total_eve_minutes <= 141):
                                        return 'False'
                                if (total_eve_minutes <= 139.42825):
                                    if (customer_service_calls > 1):
                                        if (total_eve_minutes > 77.075):
                                            if (total_eve_minutes > 123.02619):
                                                if (total_eve_minutes > 131.75):
                                                    return 'False'
                                                if (total_eve_minutes <= 131.75):
                                                    return 'False'
                                            if (total_eve_minutes <= 123.02619):
                                                return 'False'
                                        if (total_eve_minutes <= 77.075):
                                            return 'False'
                                    if (customer_service_calls <= 1):
                                        return 'False'
            if (international_plan == 'Yes'):
                if (total_day_charge > 37.49193):
                    if (total_eve_minutes is None):
                        return 'False'
                    if (total_eve_minutes > 224.1):
                        return 'True'
                    if (total_eve_minutes <= 224.1):
                        if (total_eve_minutes > 104.925):
                            if (total_eve_minutes > 219.6):
                                return 'False'
                            if (total_eve_minutes <= 219.6):
                                if (total_eve_minutes > 215.25):
                                    return 'True'
                                if (total_eve_minutes <= 215.25):
                                    if (total_day_charge > 37.735):
                                        if (total_day_charge > 38.125):
                                            if (total_eve_minutes > 210.2):
                                                return 'False'
                                            if (total_eve_minutes <= 210.2):
                                                if (total_eve_minutes > 195.9):
                                                    return 'True'
                                                if (total_eve_minutes <= 195.9):
                                                    if (total_eve_minutes > 187.8):
                                                        return 'False'
                                                    if (total_eve_minutes <= 187.8):
                                                        if (customer_service_calls > 1):
                                                            return 'False'
                                                        if (customer_service_calls <= 1):
                                                            return 'True'
                                        if (total_day_charge <= 38.125):
                                            return 'True'
                                    if (total_day_charge <= 37.735):
                                        return 'False'
                        if (total_eve_minutes <= 104.925):
                            return 'False'
                if (total_day_charge <= 37.49193):
                    if (customer_service_calls > 0):
                        if (total_day_charge > 35.15533):
                            if (total_eve_minutes is None):
                                return 'False'
                            if (total_eve_minutes > 281.1):
                                return 'True'
                            if (total_eve_minutes <= 281.1):
                                return 'False'
                        if (total_day_charge <= 35.15533):
                            if (customer_service_calls > 1):
                                if (total_day_charge > 16.515):
                                    if (total_day_charge > 28.7625):
                                        return 'False'
                                    if (total_day_charge <= 28.7625):
                                        if (total_day_charge > 20.6575):
                                            if (total_day_charge > 21.54):
                                                if (total_day_charge > 22.1):
                                                    if (total_day_charge > 23.03):
                                                        if (total_day_charge > 26.66):
                                                            return 'True'
                                                        if (total_day_charge <= 26.66):
                                                            return 'False'
                                                    if (total_day_charge <= 23.03):
                                                        return 'True'
                                                if (total_day_charge <= 22.1):
                                                    return 'False'
                                            if (total_day_charge <= 21.54):
                                                return 'True'
                                        if (total_day_charge <= 20.6575):
                                            if (total_day_charge > 17.265):
                                                return 'False'
                                            if (total_day_charge <= 17.265):
                                                return 'True'
                                if (total_day_charge <= 16.515):
                                    return 'False'
                            if (customer_service_calls <= 1):
                                if (total_eve_minutes is None):
                                    return 'False'
                                if (total_eve_minutes > 156.85):
                                    if (total_eve_minutes > 183.125):
                                        if (total_eve_minutes > 280.95):
                                            if (total_day_charge > 17.055):
                                                return 'False'
                                            if (total_day_charge <= 17.055):
                                                return 'True'
                                        if (total_eve_minutes <= 280.95):
                                            if (total_eve_minutes > 259.575):
                                                return 'False'
                                            if (total_eve_minutes <= 259.575):
                                                if (total_eve_minutes > 219.05):
                                                    if (total_eve_minutes > 226.1):
                                                        if (total_day_charge > 31.255):
                                                            return 'True'
                                                        if (total_day_charge <= 31.255):
                                                            return 'False'
                                                    if (total_eve_minutes <= 226.1):
                                                        return 'True'
                                                if (total_eve_minutes <= 219.05):
                                                    return 'False'
                                    if (total_eve_minutes <= 183.125):
                                        if (total_day_charge > 32.82):
                                            return 'True'
                                        if (total_day_charge <= 32.82):
                                            if (total_day_charge > 30.915):
                                                return 'False'
                                            if (total_day_charge <= 30.915):
                                                if (total_day_charge > 28.12):
                                                    return 'True'
                                                if (total_day_charge <= 28.12):
                                                    return 'False'
                                if (total_eve_minutes <= 156.85):
                                    return 'False'
                    if (customer_service_calls <= 0):
                        if (total_eve_minutes is None):
                            return 'False'
                        if (total_eve_minutes > 281.65):
                            return 'False'
                        if (total_eve_minutes <= 281.65):
                            if (total_eve_minutes > 224.6):
                                return 'True'
                            if (total_eve_minutes <= 224.6):
                                if (total_eve_minutes > 122.9):
                                    return 'False'
                                if (total_eve_minutes <= 122.9):
                                    return 'True'