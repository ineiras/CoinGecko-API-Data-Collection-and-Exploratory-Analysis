import pandas as pd
import requests
import glob
import json
import time
import pathlib 
import os

# 'API URL without endpoints:
base_url = "https://api.coingecko.com/api/v3"   

# Format of the response & API Key used for the reques:
headers = {
    "accept" : "application/json", 
    "x-cg-demo-api-key" : "CG-e5hee84HHtg9vmTgq7t6abkX", 
    }

# Endpoint used to get the first 15 coins ordered by market cap. (Coins with most influence/importance)
market_top_coins_end = "/coins/markets?vs_currency=eur&order=market_cap_desc&per_page=15" 

# Function to adquire names, id's & symbols for each coin:
def obtain_fields(endpoint):
    """
    This function does a request to the API for extract the fields name, id and symbol of the coins present in the endpoint.
    It returns the fields in json format.
    """

    #R equest to the API:
    r = requests.get(url=base_url + endpoint , headers=headers) 
    if (r.status_code != 200):
        print(f"Error {r.status_code} at request!")
        return None
    
    # Converts into JSON:
    coins_data = r.json() 
    return coins_data

coins_data = obtain_fields(market_top_coins_end)

# Function used to reconvert de json result of "obtain_fields" into a dicctionary:
def make_dict(response_json):
    """ 
    Function that iterates over the JSON response with the objective of 
    extract id's, names and symbols of the coins we will use latter for building de Dataframe.
    Returns the result as a dict.
    """
    if response_json == None:
        return
    
    # Obtaining fields:
    coin_id = []
    coin_name = []
    coin_symbol = []

    for coin in response_json:
        coin_id.append(coin["id"])
        coin_name.append(coin["name"])
        coin_symbol.append(coin["symbol"])

    # Building the dict:
    coins_dictionnary = {
        "id" : coin_id,
        "name" : coin_name,
        "symbol" : coin_symbol
        }
    return coins_dictionnary

coin_dict = make_dict(coins_data)

# Function used to obtin market information of each coin using the ID.
def request_and_append(id):
    """ 
    Funtion that does a request to the API using the coin ID obtainig as a response information 
    about the price, market cap, volume and market data.
    """

    # Defining endpoints & request to the API:
    endpoint = "/coins/" + id + "/market_chart?vs_currency=eur&days=30"
    r = requests.get(url=base_url + endpoint, headers=headers)
    if (r.status_code != 200):
        print(f"Error {r.status_code} at request!")
        return None
    data = r.json()

    # Append the results of the first request into the second:
    current_index = coin_dict["id"].index(id)
    data["id"] = coin_dict["id"][current_index]
    data["name"] = coin_dict["name"][current_index]
    data["symbol"] = coin_dict["symbol"][current_index]
    return data


# Function used for save the JSON into a list.
json_coin_list = []
def obtain_json(coin_list):
    """
    Function designed to obtain and save JSON's into a list.
    """
    if coin_dict is None:
        print("coin_dict empty")
        return
    
    # Applying "request_and_append" to each coin & appending into a list:
    for i, id in enumerate(coin_dict["id"]):
        data = request_and_append(coin_dict["id"][i])
        if data is None:
            continue
        coin_list.append(data)
        # Just for security (I'think it's a good practice)
        time.sleep(0.25)

# Iterates over the list, transform each JSON into Dataframe and save its locally:
def conv_and_merge_df(coins_listed, path):
    """ 
    Funtion that creates a dataframe after joining on (merging) timestamps and
    saves it locally in the "path" definined in csv format.
    """
    os.makedirs(path, exist_ok=True)
    for coin in coins_listed:

        # At first we create 3 df (one for each key) with 2 columns (timestamp, value).
        prices = coin["prices"]
        market_caps = coin["market_caps"]
        total_volumes = coin["total_volumes"]
        data_prices = pd.DataFrame(prices, columns=["timestamp" , "price"])
        data_market_caps = pd.DataFrame(market_caps, columns=["timestamp", "market_cap"])
        data_total_volumes = pd.DataFrame(total_volumes, columns=["timestamp", "total_volume"])
        
        # Add metadata:
        data_prices["id"] = coin["id"]
        data_prices["name"] = coin["name"].replace(" ", "_").lower() 
        data_prices["symbol"] = coin["symbol"]

        # Merge all df's on timestamp:
        data = data_prices.merge(data_market_caps, on="timestamp", how="inner").merge(data_total_volumes, on="timestamp", how="inner") # Usamos Inner por el momento.
        data.to_csv(f"{path}{coin["name"].replace(" ", "_").lower()}.csv", sep="," ,index=False )

obtain_json(json_coin_list)
conv_and_merge_df(json_coin_list, "../data/raw_data/")

# Script for concat the CSV's into one:
def concat_csv(csv_name):
    """
    List and merge all the CSV's created.
    It returns all them merged into the relative path data/raw_data/ as 'csv_name.csv'.
    """
    # List made by the CSV's:
    csv_list = glob.glob("../data/raw_data/*.csv")

    # Transforms CSV's a Dataframe (Pandas):
    data_list = [pd.read_csv(csv) for csv in csv_list]

    # Concat of all the Dataframes:
    data = pd.concat(data_list, ignore_index=True)

    # Reconvert into a CSV:

    data = data.to_csv(f"../data/raw_data/{csv_name}.csv", sep= ",", index=False)

concat_csv("coins_data")

# Script for delete all the csv created.
def delete_csv(path):
    raw_data_files = os.listdir(path)

    # # Appending all files with .csv (extension) **Testing 'endswith'
    raw_data_csv_files = [i for i in raw_data_files if i.endswith(".csv")]

    # Removing all csv listed
    for csv in raw_data_csv_files:
        os.remove(f"{path}/{csv}")


# delete_csv("../data/raw_data")
