const crypto = require('crypto');

class GhanaPaymentDataGenerator {
  constructor() {
    this.ghanaRegions = [
      "Greater Accra", "Ashanti", "Western", "Eastern", "Northern", 
      "Upper East", "Central", "Volta", "Brong Ahafo", "Upper West"
    ];
    
    this.mobileNetworks = [
      { name: "MTN", marketShare: 0.45, prefix: ["024", "054", "055", "059"] },
      { name: "Vodafone", marketShare: 0.25, prefix: ["020", "050"] },
      { name: "AirtelTigo", marketShare: 0.25, prefix: ["026", "056", "027", "057"] },
      { name: "Glo", marketShare: 0.05, prefix: ["023", "053"] }
    ];
    
    this.banks = [
      "GCB Bank", "Ecobank Ghana", "Standard Chartered", "Fidelity Bank",
      "CAL Bank", "Zenith Bank", "Stanbic Bank", "UBA Ghana", "GT Bank", "ADB Bank"
    ];
    
    this.paymentTypes = [
      { type: "Mobile Money", weight: 0.6 },
      { type: "Bank Transfer", weight: 0.2 },
      { type: "Card Payment", weight: 0.15 },
      { type: "International Wire", weight: 0.03 },
      { type: "Remittance", weight: 0.02 }
    ];
    
    this.currencies = [
      { code: "GHS", weight: 0.75, rate: 1.0 },
      { code: "USD", weight: 0.15, rate: 12.85 },
      { code: "EUR", weight: 0.06, rate: 13.92 },
      { code: "GBP", weight: 0.03, rate: 15.74 },
      { code: "NGN", weight: 0.01, rate: 0.031 }
    ];
    
    this.ghanaNames = {
      male: ["Kwame", "Kofi", "Kwaku", "Yaw", "Fiifi", "Kwesi", "Kwadwo", "Akwasi", "Ebo", "Kojo"],
      female: ["Akosua", "Ama", "Akua", "Yaa", "Efua", "Esi", "Adwoa", "Akweley", "Abena", "Araba"],
      surnames: ["Asante", "Mensah", "Osei", "Darko", "Boateng", "Owusu", "Adjei", "Amoako", "Opoku", "Agyei"]
    };
    
    this.merchants = [
      "ECG Electricity", "Ghana Water Company", "MTN Recharge", "Vodafone Top-up",
      "Shoprite Ghana", "Game Stores", "Melcom Ghana", "Palace Shopping Mall",
      "Shell Ghana", "Total Energies", "Goil Ghana", "Star Oil Ghana"
    ];
    
    this.internationalCountries = [
      { name: "Nigeria", code: "NG", currency: "NGN" },
      { name: "USA", code: "US", currency: "USD" },
      { name: "UK", code: "GB", currency: "GBP" },
      { name: "Germany", code: "DE", currency: "EUR" },
      { name: "South Africa", code: "ZA", currency: "ZAR" },
      { name: "Ivory Coast", code: "CI", currency: "XOF" }
    ];
  }

  // Generate realistic Ghana phone number
  generatePhoneNumber() {
    const network = this.weightedRandom(this.mobileNetworks, 'marketShare');
    const prefix = network.prefix[Math.floor(Math.random() * network.prefix.length)];
    const suffix = Math.floor(Math.random() * 10000000).toString().padStart(7, '0');
    return {
      number: `+233 ${prefix} ${suffix.slice(0, 3)} ${suffix.slice(3)}`,
      network: network.name,
      raw: `233${prefix}${suffix}`
    };
  }

  // Generate realistic card numbers with Ghana bank prefixes
  generateCardNumber(bank) {
    const prefixes = {
      "GCB Bank": "5399",
      "Ecobank Ghana": "5280",
      "Standard Chartered": "4532",
      "Fidelity Bank": "5134",
      "CAL Bank": "4024",
      "Zenith Bank": "5061",
      "Stanbic Bank": "5533",
      "UBA Ghana": "5278",
      "GT Bank": "5399",
      "ADB Bank": "4532"
    };
    
    const prefix = prefixes[bank] || "5399";
    const middle = Math.floor(Math.random() * 100000000).toString().padStart(8, '0');
    const cardNumber = prefix + middle;
    
    // Luhn algorithm for valid card number
    let sum = 0;
    let alternate = false;
    for (let i = cardNumber.length - 1; i >= 0; i--) {
      let n = parseInt(cardNumber.charAt(i));
      if (alternate) {
        n *= 2;
        if (n > 9) n = (n % 10) + 1;
      }
      sum += n;
      alternate = !alternate;
    }
    
    const checkDigit = (10 - (sum % 10)) % 10;
    return cardNumber + checkDigit;
  }

  // Generate realistic transaction ID
  generateTransactionId(type) {
    const prefixes = {
      "Mobile Money": "MM",
      "Bank Transfer": "BT",
      "Card Payment": "CP",
      "International Wire": "IW",
      "Remittance": "RM"
    };
    
    const prefix = prefixes[type] || "TX";
    const date = new Date().toISOString().slice(0, 10).replace(/-/g, '');
    const random = Math.floor(Math.random() * 1000000).toString().padStart(6, '0');
    
    return `${prefix}${date}${random}`;
  }

  // Generate realistic Ghana person
  generatePerson() {
    const isMale = Math.random() > 0.5;
    const firstName = isMale ? 
      this.ghanaNames.male[Math.floor(Math.random() * this.ghanaNames.male.length)] :
      this.ghanaNames.female[Math.floor(Math.random() * this.ghanaNames.female.length)];
    
    const lastName = this.ghanaNames.surnames[Math.floor(Math.random() * this.ghanaNames.surnames.length)];
    const phone = this.generatePhoneNumber();
    const region = this.ghanaRegions[Math.floor(Math.random() * this.ghanaRegions.length)];
    
    return {
      id: crypto.randomUUID(),
      name: `${firstName} ${lastName}`,
      firstName,
      lastName,
      phone: phone.number,
      phoneRaw: phone.raw,
      network: phone.network,
      region,
      avatar: firstName.charAt(0).toUpperCase(),
      verified: Math.random() > 0.1, // 90% verified
      createdAt: new Date(Date.now() - Math.random() * 365 * 24 * 60 * 60 * 1000).toISOString()
    };
  }

  // Generate realistic transaction amount based on type
  generateAmount(type, currency = "GHS") {
    const ranges = {
      "Mobile Money": { min: 5, max: 5000 },
      "Bank Transfer": { min: 100, max: 50000 },
      "Card Payment": { min: 10, max: 2000 },
      "International Wire": { min: 500, max: 100000 },
      "Remittance": { min: 200, max: 10000 }
    };
    
    const range = ranges[type] || { min: 10, max: 1000 };
    let amount = Math.random() * (range.max - range.min) + range.min;
    
    // Apply currency conversion
    const currencyData = this.currencies.find(c => c.code === currency);
    if (currencyData && currency !== "GHS") {
      amount = amount / currencyData.rate;
    }
    
    return Math.round(amount * 100) / 100;
  }

  // Generate fraud score based on various factors
  generateFraudScore(transaction) {
    let score = 0.0;
    
    // Amount-based risk
    if (transaction.amount > 10000) score += 0.3;
    else if (transaction.amount > 5000) score += 0.2;
    else if (transaction.amount < 10) score += 0.1;
    
    // Time-based risk (late night transactions)
    const hour = new Date(transaction.timestamp).getHours();
    if (hour >= 23 || hour <= 5) score += 0.2;
    
    // International transaction risk
    if (transaction.international) score += 0.3;
    
    // Frequency risk simulation
    if (Math.random() > 0.95) score += 0.4; // 5% chance of high-frequency risk
    
    // Random baseline fraud risk
    score += Math.random() * 0.2;
    
    return Math.min(Math.round(score * 1000) / 1000, 1.0);
  }

  // Helper function for weighted random selection
  weightedRandom(items, weightKey) {
    const totalWeight = items.reduce((sum, item) => sum + item[weightKey], 0);
    let random = Math.random() * totalWeight;
    
    for (const item of items) {
      random -= item[weightKey];
      if (random <= 0) return item;
    }
    
    return items[items.length - 1];
  }

  // Generate a single realistic transaction
  generateTransaction(options = {}) {
    const paymentType = this.weightedRandom(this.paymentTypes, 'weight');
    const currency = this.weightedRandom(this.currencies, 'weight');
    const amount = this.generateAmount(paymentType.type, currency.code);
    const sender = this.generatePerson();
    const recipient = this.generatePerson();
    const timestamp = options.timestamp || new Date(Date.now() - Math.random() * 7 * 24 * 60 * 60 * 1000);
    
    const transaction = {
      id: this.generateTransactionId(paymentType.type),
      timestamp: timestamp.toISOString(),
      amount,
      currency: currency.code,
      type: paymentType.type,
      status: this.generateStatus(),
      sender,
      recipient,
      region: sender.region,
      international: Math.random() > 0.8,
      quantum_secured: Math.random() > 0.2, // 80% quantum secured
      reference: `REF${Date.now()}${Math.floor(Math.random() * 1000)}`,
      description: this.generateDescription(paymentType.type),
      fees: this.calculateFees(amount, paymentType.type),
      exchange_rate: currency.code !== "GHS" ? currency.rate : null
    };

    // Add type-specific data
    if (paymentType.type === "Mobile Money") {
      transaction.mobile_network = sender.network;
      transaction.mobile_number = sender.phone;
    } else if (paymentType.type === "Bank Transfer" || paymentType.type === "Card Payment") {
      const bank = this.banks[Math.floor(Math.random() * this.banks.length)];
      transaction.bank = bank;
      if (paymentType.type === "Card Payment") {
        transaction.card_number = this.generateCardNumber(bank);
        transaction.card_type = Math.random() > 0.7 ? "Credit" : "Debit";
        transaction.card_last4 = transaction.card_number.slice(-4);
      }
    } else if (paymentType.type === "International Wire" || paymentType.type === "Remittance") {
      const country = this.internationalCountries[Math.floor(Math.random() * this.internationalCountries.length)];
      transaction.destination_country = country.name;
      transaction.destination_currency = country.currency;
      transaction.international = true;
    }

    // Generate fraud score
    transaction.fraud_score = this.generateFraudScore(transaction);
    
    // Add metadata
    transaction.created_at = transaction.timestamp;
    transaction.updated_at = transaction.timestamp;
    transaction.user_agent = this.generateUserAgent();
    transaction.ip_address = this.generateIPAddress();
    
    return transaction;
  }

  generateStatus() {
    const statuses = [
      { status: "completed", weight: 0.85 },
      { status: "processing", weight: 0.10 },
      { status: "failed", weight: 0.04 },
      { status: "blocked", weight: 0.01 }
    ];
    
    return this.weightedRandom(statuses, 'weight').status;
  }

  generateDescription(type) {
    const descriptions = {
      "Mobile Money": ["Mobile top-up", "Airtime purchase", "Data bundle", "Mobile payment", "Cash transfer"],
      "Bank Transfer": ["Salary payment", "Business transfer", "Personal transfer", "Loan payment", "Investment"],
      "Card Payment": ["Online purchase", "POS payment", "ATM withdrawal", "Subscription", "Shopping"],
      "International Wire": ["Business payment", "Family support", "Investment transfer", "Trade payment"],
      "Remittance": ["Family support", "Personal transfer", "Gift money", "Emergency support"]
    };
    
    const typeDescriptions = descriptions[type] || ["Payment"];
    return typeDescriptions[Math.floor(Math.random() * typeDescriptions.length)];
  }

  calculateFees(amount, type) {
    const feeStructures = {
      "Mobile Money": { rate: 0.01, min: 0.50, max: 10.00 },
      "Bank Transfer": { rate: 0.005, min: 2.00, max: 25.00 },
      "Card Payment": { rate: 0.015, min: 1.00, max: 15.00 },
      "International Wire": { rate: 0.02, min: 15.00, max: 100.00 },
      "Remittance": { rate: 0.025, min: 10.00, max: 50.00 }
    };
    
    const structure = feeStructures[type] || { rate: 0.01, min: 1.00, max: 10.00 };
    const calculatedFee = amount * structure.rate;
    
    return Math.min(Math.max(calculatedFee, structure.min), structure.max);
  }

  generateUserAgent() {
    const agents = [
      "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15",
      "Mozilla/5.0 (Android 11; Mobile; rv:89.0) Gecko/89.0 Firefox/89.0",
      "Mozilla/5.0 (Linux; Android 11; SM-G991B) AppleWebKit/537.36",
      "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    ];
    
    return agents[Math.floor(Math.random() * agents.length)];
  }

  generateIPAddress() {
    // Ghana IP ranges (simplified)
    const ghanaRanges = [
      "196.216", "41.66", "41.242", "102.176", "102.184"
    ];
    
    const range = ghanaRanges[Math.floor(Math.random() * ghanaRanges.length)];
    const third = Math.floor(Math.random() * 256);
    const fourth = Math.floor(Math.random() * 256);
    
    return `${range}.${third}.${fourth}`;
  }

  // Generate batch of transactions
  generateTransactionBatch(count = 100, timeRange = 7) {
    const transactions = [];
    const now = Date.now();
    
    for (let i = 0; i < count; i++) {
      const timestamp = new Date(now - Math.random() * timeRange * 24 * 60 * 60 * 1000);
      transactions.push(this.generateTransaction({ timestamp }));
    }
    
    return transactions.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
  }

  // Generate real-time transaction stream
  generateRealtimeTransaction() {
    return this.generateTransaction({ timestamp: new Date() });
  }

  // Generate user cards
  generateUserCards(userId, count = 3) {
    const cards = [];
    
    for (let i = 0; i < count; i++) {
      const bank = this.banks[Math.floor(Math.random() * this.banks.length)];
      const cardNumber = this.generateCardNumber(bank);
      const cardType = Math.random() > 0.6 ? "Credit" : "Debit";
      
      cards.push({
        id: crypto.randomUUID(),
        userId,
        bank,
        cardNumber,
        last4: cardNumber.slice(-4),
        cardType,
        balance: Math.random() * 50000 + 1000,
        limit: cardType === "Credit" ? Math.random() * 50000 + 5000 : null,
        expiryMonth: Math.floor(Math.random() * 12) + 1,
        expiryYear: new Date().getFullYear() + Math.floor(Math.random() * 5) + 1,
        isActive: Math.random() > 0.1,
        createdAt: new Date(Date.now() - Math.random() * 365 * 24 * 60 * 60 * 1000).toISOString()
      });
    }
    
    return cards;
  }

  // Generate wallet balances
  generateWalletBalance() {
    return {
      ghs: Math.random() * 100000 + 500,
      usd: Math.random() * 5000 + 50,
      eur: Math.random() * 2000 + 20,
      gbp: Math.random() * 1500 + 15,
      total_ghs: null // Will be calculated
    };
  }
}

module.exports = GhanaPaymentDataGenerator;
