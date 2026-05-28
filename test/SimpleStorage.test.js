const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("SimpleStorage Security Tests", function () {

    let contract;
    let owner;
    let attacker;

    // Runs before each test
    beforeEach(async function () {

        [owner, attacker] = await ethers.getSigners();

        const Factory = await ethers.getContractFactory("SimpleStorage");

        contract = await Factory.deploy();

        await contract.waitForDeployment();
    });

    // Test 1
    it("Allows owner to set value", async function () {

        await contract.setValue(100);

        expect(
            await contract.getValue()
        ).to.equal(100);
    });

    // Test 2
    it("Prevents non-owner from setting value", async function () {

        await expect(

            contract
                .connect(attacker)
                .setValue(999)

        ).to.be.revertedWith("Not authorised");
    });

    // Test 3
    it("Emits ValueUpdated event", async function () {

        await expect(
            contract.setValue(42)
        )
        .to.emit(contract, "ValueUpdated")
        .withArgs(owner.address, 42);
    });

    // Test 4 (Additional Test)
    it("Initial stored value should be zero", async function () {

        const value = await contract.getValue();

        expect(value).to.equal(0);
    });
});