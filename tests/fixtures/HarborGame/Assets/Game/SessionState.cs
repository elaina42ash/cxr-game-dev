using System;
public sealed class SessionState {
    public int Coins { get; private set; }
    public event Action<int> CoinsChanged;
    public SessionState(int coins) { Coins = coins; }
    public void AddCoins(int amount) { Coins += amount; CoinsChanged?.Invoke(Coins); }
}
