using System.Collections;
using UnityEngine;
public static class GameServices {
    public static GameConfig Config { get; private set; }
    public static SessionState Session { get; private set; }
    public static IEnumerator LoadRoutine() {
        var request = Resources.LoadAsync<GameConfig>("GameConfig");
        yield return request;
        Config = (GameConfig)request.asset;
        Session = new SessionState(PlayerPrefs.GetInt("coins", 0));
    }
    public static void Save() {
        PlayerPrefs.SetInt("coins", Session.Coins);
        PlayerPrefs.Save();
    }
}
