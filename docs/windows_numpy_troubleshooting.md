# Windows NumPy DLL blocked by Application Control

A successful `pip install` does not prove that a compiled extension can be imported. The earlier environment reported:

`ImportError: DLL load failed while importing _multiarray_umath: An Application Control policy has blocked this file.`

This points to a Windows application-control/security policy blocking a binary, rather than a normal Python syntax error. Do not disable Windows security or bypass organisational policy.

Safe diagnostic route:
1. Open Event Viewer (`eventvwr.msc`).
2. Navigate to Applications and Services Logs > Microsoft > Windows > CodeIntegrity > Operational.
3. Inspect events at the time of the failed import, especially relevant blocked-file events.
4. Record the blocked file path and policy/event details.
5. If this is a managed device, ask the administrator to approve the required trusted package/binary through the approved process.

The current simulator, CSV export, and `unittest` tests use only the Python standard library, so they can be developed and tested without NumPy. Re-test NumPy after the policy issue is resolved. Do not report NumPy/scikit-learn as working until imports succeed.
