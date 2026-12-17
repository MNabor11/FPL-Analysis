import pandas as pd
from flask import Flask, render_template, jsonify, request
from FPLLeagueDataI2 import GettingLeagueData, elementData, fplData
from OldSeasonDataI2 import S2526Total, S2425Total, S2324Total
from OldWeeklyDataI2 import S2526Weekly, S2425Weekly, S2324Weekly
import numpy as np

getting_seasonT = True

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("fantasy.html")
@app.route("/login")
def login():
    return render_template("logIn.html")



@app.route("/api/player-stats")
def main():
    while True:

        user_league_id = input("(-9999 to cancel)\nEnter league ID: ")
        clientLeague_id = request.args.get("leagueID")
        if clientLeague_id.isdigit():

            # pulling league name and manager data
            try:
                league = GettingLeagueData(user_league_id)
                league_name, manager_data_df, league_id = league.get_league_data()
                print(f"League Name: {league_name} ID: {league_id}")
                print(manager_data_df)  # manager data frame
            except Exception:
                print("Error: Invalid league id")

            # getting manager players and player id's

            element_player_data = elementData(user_league_id)
            player_element_df = element_player_data.get_element_data()
            # print(player_element_df)

   # getting the players data
            fpl_Data = fplData(user_league_id)
            fpl_player_data_df = fpl_Data.get_fpl_data()  # fpl player data frame
            fpl_teams_data_df = fpl_Data.get_fpl_teams()  # teams data frame
            # print(fpl_teams_data_df)

            changing_player_postion = {1: "GKP", 2: "DEF", 3: "MID", 4: "FWD"}
            fpl_player_data_df['Position'] = fpl_player_data_df['Position'].map(
                changing_player_postion)
            # print(fpl_player_data_df)

            merge_player = pd.merge(
                player_element_df, fpl_player_data_df, left_on="Player ID", right_on="ID", how="right").drop(columns=['ID'])
            # print(merge_player)
            merge_manager_player = pd.merge(
                manager_data_df, merge_player, left_on='ID', right_on="Owner", how="inner").drop(columns=['Owner'])
            # print(merge_manager_player.tail(30))

            # old total season data s23 - s2526
            """get_old_season_data = input(
                "Do you want to get old season data? (y/n): ").lower()
            if get_old_season_data == "y":
                # total season data for 25/26
                s2526_season_total = S2526Total()
                s2526_total_df = s2526_season_total.get_s2526_data()
                print(s2526_total_df.sort_values(
                    by="Total Points", ascending=False))

                stat_column = ["Assists", "Goals"]
                stats_array = s2526_total_df[stat_column].to_numpy(
                    dtype=np.float16)
                print('--- NumPy Array ---')
                print(stats_array)
                print("Shape: ", stats_array.shape)
                print("Type Shi\n")

                # total season data for 24/25
                s2425_season_total = S2425Total()
                s2425_total_df = s2425_season_total.get_s2425_data()  # total season data for 24/25
                print(s2425_total_df.sort_values(
                    by="Total Points", ascending=False))

                # total season data for 23/24
                s2324_season_total = S2324Total()
                s2324_total_df = s2324_season_total.get_s2324_data()  # total season data for 23/24
                print(s2324_total_df.sort_values(
                    by="Total Points", ascending=False))

            elif get_old_season_data == "n":
                print("Skipping old season data.")
            else:
                print("Invalid input. Please enter 'y' or 'n'.")"""
        elif user_league_id != -9999:
            print("Ending...")
            break
        elif not user_league_id.isdigit():
            print("Invalid input \nTry again...\n")
        else:
            print("Invalid")
    return jsonify(merge_manager_player.to_dict(orient='records'))


if __name__ == "__main__":
    app.run(debug=True)
