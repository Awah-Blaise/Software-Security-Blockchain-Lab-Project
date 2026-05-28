// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

// ⚠️ INTENTIONALLY VULNERABLE — FOR EDUCATIONAL PURPOSES ONLY

contract VulnerableBank {

    // Stores ETH balance for each user
    mapping(address => uint256) public balances;

    // Deposit ETH into contract
    function deposit() public payable {
        balances[msg.sender] += msg.value;
    }

    // Vulnerable withdraw function
    function withdraw() public {

        uint256 amount = balances[msg.sender];

        require(amount > 0, "No balance available");

        // ❌ VULNERABILITY:
        // Sends ETH BEFORE updating balance
        (bool success, ) = msg.sender.call{value: amount}("");

        require(success, "Transfer failed");

        // Balance updated AFTER transfer
        balances[msg.sender] = 0;
    }

    // Check contract balance
    function getContractBalance() public view returns(uint256) {
        return address(this).balance;
    }
}