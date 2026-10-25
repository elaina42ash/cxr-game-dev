using System;
public sealed class WorldInteraction
{
    public bool IsPending { get; private set; }
    public bool IsComplete { get; private set; }
    public event Action ActivationStarted;
    public event Action ActivationCompleted;
    public event Action<bool> Restored;
    public bool Activate()
    {
        if (IsPending || IsComplete) return false;
        IsPending = true;
        ActivationStarted?.Invoke();
        return true;
    }
    public void CompleteActivation()
    {
        if (!IsPending) return;
        IsPending = false;
        IsComplete = true;
        ActivationCompleted?.Invoke();
    }
    public void CancelActivation() { IsPending = false; }
    public void Restore(bool completed)
    {
        IsPending = false;
        IsComplete = completed;
        Restored?.Invoke(completed);
    }
}
