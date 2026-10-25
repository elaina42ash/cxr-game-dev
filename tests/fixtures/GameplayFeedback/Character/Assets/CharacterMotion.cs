using System;
public sealed class CharacterMotion
{
    public bool IsDashing { get; private set; }
    public event Action DashAccepted;
    public event Action DashEnded;
    public bool TryStartDash()
    {
        if (IsDashing) return false;
        IsDashing = true;
        DashAccepted?.Invoke();
        return true;
    }
    public void EndDash()
    {
        if (!IsDashing) return;
        IsDashing = false;
        DashEnded?.Invoke();
    }
}
