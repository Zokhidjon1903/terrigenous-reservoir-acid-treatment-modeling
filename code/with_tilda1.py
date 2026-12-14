from pathlib import Path
from math import exp

import numpy as np

def terrigen(p_well):

    # ******* Гидродинамические показатели ******** #

    # ******* Кислотная компонента ******* #
    roA = 850  # плотность кислоты
    dE = 9561  # Делта Е - энергия активации 86400
    TEMP = 373  # Температура
    R = 8.314  # газовая постоянная
    Ef0 = 1.39e-7  #
    MA = 20.0063  # молекулярный вес кислоты
    # a0 = 0.2
    Ef = Ef0 * exp(-dE / (R * TEMP))  # константа скорость реакции (соотношение Аррениуса)
    a0 = 100  # начальная удельная поверхность
    cA0 = 0  # начальная массовая концентрация кислоты
    D = 1e-9  # коэффициент молекулярной диффузии
    myuHF = 3.5e-4

    # ******* Гидрокисная кремная компонента ******* #
    roS = 1050  # плотность гидрокисного кремния
    cS0 = 0  # начальная массовая концентрация гидрокисного кремния
    gamS = 0.400349496  # количество переходящей в воду массы гидрокисного кремния на единицу массы кислоты
    myuS = 5e-4

    # ******* Кремнофтористоводородная кислотная компонента ******* #
    roHS = 600  # плотность фторида кремния
    cHS0 = 0  # начальная массовая концентрация кремнофтористоводородной кислоты
    gamHS = 1.200379683  # количество переходящей в воду массы кремнофтористоводородной кислоты на единицу массы кислоты
    myuHS = 2e-5

    # ******* Водная компонента ******* #
    roW_komp = 1000  # плотность водной комноненты
    # myuW_komp = 176.8e-6  # вязкость водной комноненты
    myuW_komp = 2.87e-4  # вязкость водной комноненты
    cw_komp0 = 1  # начальная массовая концентрация водной компоненты
    gamW_komp = 0.150079827  # количество переходящей в раствор массы воды на единицу массы кислоты

    # ******* Водная фаза ******* #
    sW0 = 0.4  # начальная насыщенность порового пространства водой
    roW0 = cA0 * roA + cS0 * roS + cHS0 * roHS + cw_komp0 * roW_komp
    JW0 = 0
    sWE = 0.2

    # ******* Нефтяная фаза ******* #
    sO0 = 0.6  # начальная насыщенность порового пространства нефтью
    roO0 = 780  # плотность нефти
    # myuO = 807.2e-6  # вязкость нефтяной фазы
    myuO = 1e-3  # вязкость нефтяной фазы
    betJ = 1e-9

    # Горная порода
    roM = 2650  #
    gamM = 0.750809  #
    m0 = 0.23  #
    K0 = 1e-15

    p0 = 2e+6  #
    p_0 = 2e+6  #
    p_well = p_well
    cW_well = 0.97
    cA_well = 0.03

    # # ******* Параметры сетки ******** # #

    L = 30  #
    h = 0.05  #
    N = int(L / h)  #

    tMax = 30*86400  #
    tau = (1000)
    Time = int(tMax / tau)  #

    # ******** Матрицы ******** #

    m = np.zeros((Time + 1, N + 1))  #
    a = np.zeros((Time + 1, N + 1))
    cA = np.zeros((Time + 1, N + 1))  #
    cS = np.zeros((Time + 1, N + 1))  #
    cHS = np.zeros((Time + 1, N + 1))  #
    cW = np.zeros((Time + 1, N + 1))  #
    sW = np.zeros((Time + 1, N + 1))  #
    sO = np.zeros((Time + 1, N + 1))  #
    JA = np.zeros((Time + 1, N + 1))  #
    JS = np.zeros((Time + 1, N + 1))  #
    JHS = np.zeros((Time + 1, N + 1))  #
    JW_komp = np.zeros((Time + 1, N + 1))  #
    JW = np.zeros((Time + 1, N + 1))  #
    JM = np.zeros((Time + 1, N + 1))
    roW = np.zeros((Time + 1, N + 1))  #
    roO = np.zeros((Time + 1, N + 1))  #
    p = np.zeros((Time + 1, N + 1))  #
    vW = np.zeros((Time + 1, N + 1))  #
    vO = np.zeros((Time + 1, N + 1))  #
    K = np.zeros((Time + 1, N + 1))
    kW = np.zeros((Time + 1, N + 1))
    kO = np.zeros((Time + 1, N + 1))
    myuW = np.zeros((Time + 1, N + 1))

    xf = np.zeros(Time + 1)  #

    mroAcASW = np.zeros(N + 1)
    mroScSSW = np.zeros(N + 1)
    mroHScHSSW = np.zeros(N + 1)
    mroWKcWSW = np.zeros(N + 1)
    mroWSW = np.zeros(N + 1)
    mroOSO = np.zeros(N + 1)
    mroM = np.zeros(N + 1)
    m_tilda = np.zeros(N + 1)
    K_tilda = np.zeros(N + 1)
    roW_tilda = np.zeros(N + 1)
    roO_tilda = np.zeros(N + 1)
    p_tilda = np.zeros(N + 1)
    vW_tilda = np.zeros(N + 1)
    vO_tilda = np.zeros(N + 1)
    sW_tilda = np.zeros(N + 1)
    sO_tilda = np.zeros(N + 1)
    kW_tilda = np.zeros(N + 1)
    kO_tilda = np.zeros(N + 1)
    cA_tilda = np.zeros(N + 1)
    cS_tilda = np.zeros(N + 1)
    cHS_tilda = np.zeros(N + 1)
    cW_tilda = np.zeros(N + 1)
    DMcA = np.zeros(N + 1)
    DMcS = np.zeros(N + 1)
    DMcHS = np.zeros(N + 1)
    DMcW = np.zeros(N + 1)
    DMW = np.zeros(N + 1)
    DMO = np.zeros(N + 1)

    # ****** Начальные условия ****** #

    for i in range(N + 1):
        m[0, i] = m0
        cA[0, i] = 0
        cS[0, i] = 0
        cHS[0, i] = 0
        cW[0, i] = 1
        sW[0, i] = sW0
        sO[0, i] = sO0
        roW[0, i] = roW0
        roO[0, i] = roO0
        p[0, i] = p0
        K[0, i] = K0
        a[0, i] = a0
        kW[0, i] = (sW[0, i] - sWE) / (1 - sWE)
        kO[0, i] = (1 - sW[0, i]) / (1 - sWE)
        myuW[0, i] = myuW_komp

        m_tilda[i] = m0
        K_tilda[i] = K0
        roW_tilda[i] = roW_komp
        roO_tilda[i] = roO0
        sW_tilda[i] = sW0
        sO_tilda[i] = sO0
        kW_tilda[i] = kW[0, i]
        kO_tilda[i] = kO[0, i]
        p_tilda[i] = p0
        cA_tilda[i] = 0
        cS_tilda[i] = 0
        cHS_tilda[i] = 0
        cW_tilda[i] = 1
    xf[0] = 0
    # ****** Граничные условия ****** #

    for j in range(Time + 1):
        p[j, 0] = p_well
        p[j, N] = p0
        sW[j, 0] = 1
        sO[j, 0] = 0
        m[j, 0] = m0
        K[j, 0] = K0
        a[j, 0] = 0.23
        cW[j, 0] = cW_well
        cA[j, 0] = cA_well
        cS[j, 0] = 0
        cHS[j, 0] = 0
        kO[j, 0] = 0
        kW[j, 0] = 1
        roW[j, 0] = cA_well * roA + cW_well * roW_komp
        roO[j, 0] = roO0

    for j in range(Time):

        # m_tilda[0] = m0
        # K_tilda[0] = 0
        sW_tilda[0] = 1
        sO_tilda[0] = 0
        # kW_tilda[0] = kW[j, 1]
        # kO_tilda[0] = kO[j, 1]
        cA_tilda[0] = cA_well
        cW_tilda[0] = cW_well
        cS_tilda[0] = 0
        cHS_tilda[0] = 0
        roW_tilda[0] = roA * cA_well + roW_komp * cW_well
        roO_tilda[0] = roO0

        for i in range(N + 1):
            # Первый этап

            JA[j, i] = Ef * a[j, i] * cA[j, i] * roA
            JS[j, i] = gamS * JA[j, i]
            JHS[j, i] = gamHS * JA[j, i]
            JW_komp[j, i] = gamW_komp * JA[j, i]
            JM[j, i] = gamM * JA[j, i]
            JW[j, i] = -JA[j, i] + JS[j, i] + JHS[j, i] + JW_komp[j, i]

        for i in range(1, N):
            first = (((m[j, i - 1] + m[j, i]) / 2) * cA[j, i - 1] * sW[j, i - 1])
            second = ((m[j, i - 1] + m[j, i]) / 2 + (m[j, i] + m[j, i + 1]) / 2) * cA[j, i] * sW[j, i]
            third = (((m[j, i] + m[j, i + 1]) / 2) * cA[j, i + 1] * sW[j, i + 1])
            qavs = first - second + third
            mroAcASW[i] = m[j, i] * roA * cA[j, i] * sW[j, i] - tau * JA[j, i] + roA * tau * D * qavs / h ** 2
            mroScSSW[i] = m[j, i] * roS * cS[j, i] * sW[j, i] + tau * JS[j, i]
            mroHScHSSW[i] = m[j, i] * roHS * cHS[j, i] * sW[j, i] + tau * JHS[j, i]
            mroWKcWSW[i] = m[j, i] * roW_komp * cW[j, i] * sW[j, i] + tau * JW_komp[j, i]
            mroWSW[i] = m[j, i] * roW[j, i] * sW[j, i] + tau * JW[j, i]
            mroOSO[i] = m[j, i] * roO[j, i] * sO[j, i]
            mroM[i] = m[j, i] * roM + tau * JM[j, i]
            m_tilda[i] = mroM[i] / roM
            K_tilda[i] = K0 * (m_tilda[i] / m0) ** 5

            # sO_tilda[i] = mroOSO[i] / (m_tilda[i] * roO[j, i])
            # sW_tilda[i] = 1.0 - sO_tilda[i]

            VA = mroAcASW[i] / roA
            VS = mroScSSW[i] / roS
            VHS = mroHScHSSW[i] / roHS
            VW0 = mroWKcWSW[i] / roW_komp

            VolW = VA + VS + VHS + VW0
            VolO = mroOSO[i]/roO[j, i]

            VolFluid = VolW + VolO

            sW_tilda[i] = VolW / VolFluid
            sO_tilda[i] = VolO / VolFluid

            roW_tilda[i] = cA[j, i] * roA + cS[j, i] * roS + cHS[j, i] * roHS + cW[j, i] * roW_komp
            if False:  # optional diagnostics
                print(cA[j, i] * roA, cS[j, i] * roS, cHS[j, i] * roHS, cW[j, i] * roW_komp)
                print(cA[j, i] + cS[j, i] + cHS[j, i] + cW[j, i])
            # sW_tilda[i] = mroWSW[i] / (m_tilda[i] * roW_tilda[i])
            # sO_tilda[i] = 1 - sW_tilda[i]
            # if j == 1:
            #     print(sW[j, i], JW[j, i], mroWSW[i], m[j, i], roW[j, i])
            cA_tilda[i] = VA / VolW
            cS_tilda[i] = VS / VolW
            cHS_tilda[i] = VHS / VolW
            cW_tilda[i] = VW0 / VolW
            # cW_tilda[i] = 1 - (cA_tilda[i] + cS_tilda[i] + cHS_tilda[i])
            if sW_tilda[i] > sWE:
                kW_tilda[i] = (sW_tilda[i] - sWE) / (1 - sWE)
                kO_tilda[i] = (1 - sW_tilda[i]) / (1 - sWE)
            else:
                kW_tilda[i] = 0
                kO_tilda[i] = 1

        alpha = np.zeros(N + 1)
        beta = np.zeros(N + 1)

        alpha[1] = 0
        beta[1] = p_well
        for i in range(1, N):
            first = ((roW_tilda[i - 1] + roW_tilda[i]) / 2) * ((K_tilda[i - 1] + K_tilda[i]) / 2) * (
                    (kW_tilda[i - 1] + kW_tilda[i]) / 2) / myuW[j, i]
            second = ((roO_tilda[i - 1] + roO_tilda[i]) / 2 * (K_tilda[i - 1] + K_tilda[i]) / 2) * (
                    (kO_tilda[i - 1] + kO_tilda[i]) / 2) / myuO
            A = tau * (first + second) / (m_tilda[i] * sO_tilda[i] * roO0 * betJ * h ** 2)
            first = ((roW_tilda[i] + roW_tilda[i + 1]) / 2) * ((K_tilda[i] + K_tilda[i + 1]) / 2) * (
                    (kW_tilda[i] + kW_tilda[i + 1]) / 2) / myuW[j, i]
            second = ((roO_tilda[i] + roO_tilda[i + 1]) / 2 * (K_tilda[i] + K_tilda[i + 1]) / 2) * (
                    (kO_tilda[i] + kO_tilda[i + 1]) / 2) / myuO
            C = tau * (first + second) / (m_tilda[i] * sO_tilda[i] * roO0 * betJ * h ** 2)
            B = 1 + (A + C)
            qavs = JW[j, i] - (mroWSW[i] - m[j, i] * roW[j, i] * sW[j, i]) / tau - (roO[j, i] * (
                    m_tilda[i] * sO_tilda[i] - m[j, i] * sO[j, i])) / tau
            F = p[j, i] + (tau * qavs) / (m_tilda[i] * sO_tilda[i] * roO0 * betJ)
            alpha[i + 1] = C / (B - A * alpha[i])
            beta[i + 1] = (F + A * beta[i]) / (B - A * alpha[i])

        p_tilda[0] = p_well
        p_tilda[N] = p0

        for i in range(N - 1, 0, -1):
            p_tilda[i] = alpha[i + 1] * p_tilda[i + 1] + beta[i + 1]

        for i in range(N + 1):
            roO_tilda[i] = roO0 * (1 + betJ * (p_tilda[i] - p0))
            roW_tilda[i] = cA_tilda[i] * roA + cS_tilda[i] * roS + cHS_tilda[i] * roHS + cW_tilda[i] * roW_komp
            # sO_tilda[i] = mroOSO[i] / (m_tilda[i] * roO_tilda[i])
            # sW_tilda[i] = 1.0 - sO_tilda[i]

            # VolW = mroWSW[i] / roW_tilda[i]
            # VolO = mroOSO[i] / roO_tilda[i]
            #
            # VolFluid = VolW + VolO
            #
            # sW_tilda[i] = VolW / VolFluid
            # sO_tilda[i] = VolO / VolFluid

        # for i in range(1, N):
            # vW_tilda[i - 1] = -((K_tilda[i]) * (kW_tilda[i]) / (myuW[j, i])) * (
            #         (p_tilda[i + 1] + p_tilda[i]) / 2 - (p_tilda[i - 1] + p_tilda[i]) / 2) / h
            # vO_tilda[i - 1] = -((K_tilda[i]) * (kO_tilda[i]) / (myuO)) * (
            #         (p_tilda[i + 1] + p_tilda[i]) / 2 - (p_tilda[i - 1] + p_tilda[i]) / 2) / h

            # vW_tilda[i - 1] = -((K_tilda[i-1]+K_tilda[i])/2 * (kW_tilda[i-1]+kW_tilda[i]) / (myuW[j, i-1]+myuW[j,i])) * (
            #         (p_tilda[i + 1] + p_tilda[i]) / 2 - (p_tilda[i - 1] + p_tilda[i]) / 2) / h
            # vO_tilda[i - 1] = -((K_tilda[i-1]+K_tilda[i])/2 * (kO_tilda[i-1]+kO_tilda[i])/2 / (myuO)) * (
            #         (p_tilda[i + 1] + p_tilda[i]) / 2 - (p_tilda[i - 1] + p_tilda[i]) / 2) / h

        for i in range(N):
            vW_tilda[i] = -(K[j, i] * kW[j, i] / myuW[j, i]) * (
                    (p_tilda[i + 1] - p_tilda[i])) / (h)
            vO_tilda[i] = -(K[j, i] * kO[j, i] / myuO) * (
                    (p_tilda[i + 1] - p_tilda[i])) / (h)

        # for i in range(N):
        #     vW_tilda[i] = -((K_tilda[i-1]+K_tilda[i])/2 * (kW_tilda[i-1]+kW_tilda[i])/2 / myuW_komp) * (
        #             (p_tilda[i + 1] - p_tilda[i])) / (h)
        #     vO_tilda[i] = -(K[j, i] * kO[j, i] / myuO) * (
        #             (p_tilda[i + 1] - p_tilda[i])) / (h)

        # vW_tilda[0] = vW_tilda[1] * (vW_tilda[1]/vW_tilda[2])
        # vO_tilda[0] = vO_tilda[1] * (vO_tilda[1]/vO_tilda[2])
        vW_tilda[N] = vW_tilda[N - 1]
        vO_tilda[N] = vO_tilda[N - 1]

        # Второй этап

        # for i in range(0, N):
        #     if (vW_tilda[i + 1] + vW_tilda[i]) / 2 > 0:
        #         DMcA[i] = roA * cA_tilda[i] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #         DMcS[i] = roS * cS_tilda[i] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #         DMcHS[i] = roHS * cHS_tilda[i] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #         DMcW[i] = roW_komp * cW_tilda[i] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #         DMW[i] = roW_tilda[i] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #     else:
        #         DMcA[i] = roA * cA_tilda[i + 1] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #         DMcS[i] = roS * cS_tilda[i + 1] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #         DMcHS[i] = roHS * cHS_tilda[i + 1] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #         DMcW[i] = roW_komp * cW_tilda[i + 1] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #         DMW[i] = roW_tilda[i + 1] * (vW_tilda[i] + vW_tilda[i + 1]) * tau / 2
        #
        #     if (vO_tilda[i + 1] + vO_tilda[i]) / 2 > 0:
        #         DMO[i] = roO_tilda[i] * (vO_tilda[i] + vO_tilda[i + 1]) * tau / 2
        #     else:
        #         DMO[i] = roO_tilda[i + 1] * (vO_tilda[i] + vO_tilda[i + 1]) * tau / 2


        for i in range(0, N):
            if (vW_tilda[i]) / 2 > 0:
                DMcA[i] = roA * cA_tilda[i] * (vW_tilda[i]) * tau
                DMcS[i] = roS * cS_tilda[i] * (vW_tilda[i]) * tau
                DMcHS[i] = roHS * cHS_tilda[i] * (vW_tilda[i]) * tau
                DMcW[i] = roW_komp * cW_tilda[i] * (vW_tilda[i]) * tau
                DMW[i] = roW_tilda[i] * (vW_tilda[i]) * tau
            else:
                DMcA[i] = roA * cA_tilda[i + 1] * (vW_tilda[i]) * tau
                DMcS[i] = roS * cS_tilda[i + 1] * (vW_tilda[i]) * tau
                DMcHS[i] = roHS * cHS_tilda[i + 1] * (vW_tilda[i]) * tau
                DMcW[i] = roW_komp * cW_tilda[i + 1] * (vW_tilda[i]) * tau
                DMW[i] = roW_tilda[i + 1] * (vW_tilda[i]) * tau

            if (vO_tilda[i]) / 2 > 0:
                DMO[i] = roO_tilda[i] * (vO_tilda[i]) * tau
            else:
                DMO[i] = roO_tilda[i + 1] * (vO_tilda[i]) * tau



        # DMO[0] = 0
        # DMcA[0] = DMcA[1]
        DMcA[N] = DMcA[N - 1]
        # DMcS[0] = DMcS[1]
        DMcS[N] = DMcS[N - 1]
        # DMcHS[0] = DMcHS[1]
        DMcHS[N] = DMcHS[N - 1]
        # DMcW[0] = DMcW[1]
        DMcW[N] = DMcW[N - 1]
        # DMW[0] = DMW[1]
        DMW[N] = DMW[N - 1]
        DMO[0] = 0
        DMO[N] = DMO[N - 1]

        # Третый этап
        #
        # for i in range(N + 1):
        #
        #     JA[j+1, i] = Ef * a0 * cA_tilda[i] * roA
        #     JS[j+1, i] = gamS * JA[j+1, i]
        #     JHS[j+1, i] = gamHS * JA[j+1, i]
        #     JW_komp[j+1, i] = gamW_komp * JA[j+1, i]
        #     JM[j+1, i] = gamM * JA[j+1, i]
        #     JW[j+1, i] = -JA[j+1, i] + JS[j+1, i] + JHS[j+1, i] + JW_komp[j+1, i]

        for i in range(1, N+1):
            mroAcASW[i] = mroAcASW[i] + (DMcA[i - 1] - DMcA[i] ) / h
            mroScSSW[i] = mroScSSW[i] + ((DMcS[i - 1] - DMcS[i])) / h
            mroHScHSSW[i] = mroHScHSSW[i] + (DMcHS[i - 1] - DMcHS[i]) / h
            mroWKcWSW[i] = mroWKcWSW[i] + (DMcW[i - 1] - DMcW[i]) / h
            mroWSW[i] = mroWSW[i] + (DMW[i - 1] - DMW[i]) / h
            mroOSO[i] = mroOSO[i] + (DMO[i - 1] - DMO[i]) / h
            mroM[i] = mroM[i] + tau * JM[j+1, i]

        mroAcASW[0] = mroAcASW[1]
        mroAcASW[N] = mroAcASW[N - 1]
        mroScSSW[0] = mroScSSW[1]
        mroScSSW[N] = mroScSSW[N - 1]
        mroHScHSSW[0] = mroHScHSSW[1]
        mroHScHSSW[N] = mroHScHSSW[N - 1]
        mroWKcWSW[0] = mroWKcWSW[1]
        mroWKcWSW[N] = mroWKcWSW[N - 1]
        mroWSW[0] = mroWSW[1]
        mroWSW[N] = mroWSW[N - 1]
        mroOSO[0] = mroOSO[1]
        mroOSO[N] = mroOSO[N - 1]
        mroM[0] = mroM[1]
        mroM[N] = mroM[N - 1]

        for i in range(0, N + 1):
            m[j + 1, i] = mroM[i] / roM
            K[j + 1, i] = K0 * (m[j + 1, i] / m0) ** 5
            a[j + 1, i] = a0 * (1 - m[j + 1, i]) / (1 - m0)

            if i != 0:
                # roW[j + 1, i] = cA[j, i] * roA + cS[j, i] * roS + cHS[j, i] * roHS + cW[j, i] * roW_komp
                # sW_tilda[i] = mroWSW[i] / (m_tilda[i] * roW_tilda[i])
                # cA_tilda[i] = mroAcASW[i] / (m_tilda[i] * roA * sW_tilda[i])
                # cS_tilda[i] = mroScSSW[i] / (m_tilda[i] * roS * sW_tilda[i])
                # cHS_tilda[i] = mroHScHSSW[i] / (m_tilda[i] * roHS * sW_tilda[i])
                # cW_tilda[i] = mroWKcWSW[i] / (m_tilda[i] * roW_komp * sW_tilda[i])
                #
                # sO[j + 1, i] = mroOSO[i] / (roO_tilda[i] * m_tilda[i])
                # sW[j + 1, i] = 1 - sO[j + 1, i]

                VA = mroAcASW[i] / roA
                VS = mroScSSW[i] / roS
                VHS = mroHScHSSW[i] / roHS
                VW0 = mroWKcWSW[i] / roW_komp

                VolW = VA + VS + VHS + VW0
                VolO = mroOSO[i] / roO_tilda[i]

                VolFluid = VolW + VolO

                sW[j + 1, i] = VolW / VolFluid
                sO[j + 1, i] = VolO / VolFluid

                # sW[j + 1, i] = mroWSW[i] / (roW_tilda[i] * m_tilda[i])
                # sO[j + 1, i] = 1 - sW[j + 1, i]
                # sO[j + 1, i] = mroOSO[i] / (roO[j, i] * m[j + 1, i])
                # sW[j + 1, i] = 1 - sO[j + 1, i]
                # roW[j + 1, i] = mroWSW[i] / (m[j + 1, i] * sW[j + 1, i])
                cA[j + 1, i] = VA / VolW
                cS[j + 1, i] = VS / VolW
                cHS[j + 1, i] = VHS / VolW
                cW[j + 1, i] = VW0 / VolW
                # cW[j + 1, i] = 1 - (cA[j + 1, i]+cS[j + 1, i]+cHS[j + 1, i])

            if sW[j + 1, i] > sWE:
                kW[j + 1, i] = (sW[j + 1, i] - sWE) / (1 - sWE)
                kO[j + 1, i] = (1 - sW[j + 1, i]) / (1 - sWE)
            else:
                kW[j + 1, i] = 0
                kO[j + 1, i] = 1
        for i in range(N+1):
            myuW[j+1,i] = cA[j+1,i]*myuHF + cS[j+1,i]*myuS + cHS[j+1,i]*myuHS + cW[j+1,i]*myuW_komp
        m[j + 1, 0] = m[j+1, 1] * (m[j+1, 1]/m[j+1, 2])
        K[j + 1, 0] = K0 * (m[j + 1, 0] / m0) ** 5
        p[j + 1, :] = p_tilda[:]
        vW[j + 1, :] = vW_tilda[:]
        vO[j + 1, :] = vO_tilda[:]
        roW[j + 1, :] = roW_tilda[:]
        roO[j + 1, :] = roO_tilda[:]
        a[j + 1, 0] = a[j + 1, 1] * (a[j + 1, 1] / a[j + 1, 2])

        for i in range(N//10, -1, -1):
            if cA[j+1, i] > (1e-50):
                xf[j+1] = i * h
                break

    return [L, h, N, tMax, tau, Time, p, a, cA, cS, cHS, cW, sW, sO, JA, JS, JHS, JW_komp, JW, JM, xf,
            roW, roO, m, vW, vO, K, kW, kO, myuW, p0, m0, K0, a0, sW0, xf]

