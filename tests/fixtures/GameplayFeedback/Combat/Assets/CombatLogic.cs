using System;
public enum HitResult { Miss, Blocked, Damaged }
public sealed class CombatLogic
{
    public HitResult LastResult { get; private set; }
    public event Action<HitResult> HitResolved;
    public void ResolveHit(HitResult result)
    {
        LastResult = result;
        HitResolved?.Invoke(result);
    }
}
