import pandas as pd
from flask import Flask, render_template, jsonify, request
from py.leagueData import GettingLeagueData, elementData, fplData
import numpy as np


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("fantasy.html")
@app.route("/login")
def login():
    return render_template("logIn.html")



@app.route("/api/player-stats")
def main():
   
        clientLeague_id = request.args.get("leagueID")
        if clientLeague_id.isdigit():

            # pulling league name and manager data
            try:
                league = GettingLeagueData(clientLeague_id)
                league_name, manager_data_df, league_id = league.get_league_data()
                print(f"League Name: {league_name} ID: {league_id}")
                print(manager_data_df)  # manager data frame
            except Exception:
                print("Error: Invalid league id")

            # getting manager players and player id's

            element_player_data = elementData(clientLeague_id)
            player_element_df = element_player_data.get_element_data()
            # print(player_element_df)

   # getting the players data
            fpl_Data = fplData(clientLeague_id)
            fpl_player_data_df = fpl_Data.get_fpl_data()  # fpl player data frame
            fpl_teams_data_df = fpl_Data.get_fpl_teams()  # teams data frame
            # print(fpl_teams_data_df)

            changing_player_postion = {1: "GKP", 2: "DEF", 3: "MID", 4: "FWD"}
            fpl_player_data_df['Position'] = fpl_player_data_df['Position'].map(changing_player_postion)
            # print(fpl_player_data_df)

            merge_player = pd.merge(
                player_element_df, fpl_player_data_df, left_on="Player ID", right_on="ID", how="right").drop(columns=['ID'])
            # print(merge_player)
            merge_manager_player = pd.merge(
                manager_data_df, merge_player, left_on='ID', right_on="Owner", how="inner").drop(columns=['Owner'])
            # print(merge_manager_player.tail(30))

            return jsonify(merge_manager_player.to_dict(orient='records'))


if __name__ == "__main__":
    app.run(debug=True)
