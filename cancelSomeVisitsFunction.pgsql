CREATE OR REPLACE FUNCTION cancelSomeVisitsFunction(maxVisitCancellations INTEGER)
RETURNS INTEGER AS $$

DECLARE
    numCancelled INTEGER := 0;
    overduePayment RECORD;
    futureVisits INTEGER;
    overdueCursor CURSOR FOR
        SELECT tdv.patientID, COUNT(*) AS overdueCount
        FROM TreatmentsDuringVisits tdv
        WHERE DATE(tdv.visitStartTimestamp) <= '2024-06-04' AND tdv.wasPaymentReceived = FALSE
        GROUP BY tdv.patientID
        ORDER BY overdueCount DESC, tdv.patientID;
BEGIN
    IF maxVisitCancellations <= 0 THEN
        RETURN -1;
    END IF;

    OPEN overdueCursor;

    LOOP
        FETCH overdueCursor INTO overduePayment;
        EXIT WHEN NOT FOUND;

        SELECT COUNT(*) INTO futureVisits
        FROM Visits v
        WHERE v.patientID = overduePayment.patientID AND DATE(v.visitStartTimestamp) > '2024-06-04';

        IF numCancelled + futureVisits <= maxVisitCancellations THEN
            DELETE FROM Visits
            WHERE patientID = overduePayment.patientID AND DATE(visitStartTimestamp) > '2024-06-04';

            numCancelled := numCancelled + futureVisits;
        ELSE
            CLOSE overdueCursor;
            RETURN numCancelled;
        END IF;
    END LOOP;

    CLOSE overdueCursor;
    RETURN numCancelled;
END
$$ LANGUAGE plpgsql;